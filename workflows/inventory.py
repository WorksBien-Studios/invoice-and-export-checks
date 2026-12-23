"""Local preparation for trusted exports. No credentials, network or file changes.
Python 3.9+. Write CSV to standard output. Redirect outside the source folder.
"""
import sys,sqlite3,hashlib,csv,json,zipfile,base64,re,datetime as dt
from pathlib import Path
from contextlib import closing
from xml.etree import ElementTree as ET

class InventoryError(ValueError):
    pass
def require(b,msg):
    if not b:raise InventoryError(msg)
def sha(rows):
    h=hashlib.sha256()
    for item in sorted(rows):
        h.update(json.dumps(item,separators=(',',':'),ensure_ascii=False).encode()+b'\n')
    return h.hexdigest()
def stream(file,method):
    h=hashlib.new(method)
    for part in iter(lambda:file.read(131072),b''):h.update(part)
    return h.hexdigest()
def quote(v):
    return '"'+v.replace('"','""')+'"'
def measure(gpkg,name,identity):
    require(not Path(str(gpkg)+'-wal').exists(),'Close the project and checkpoint its GeoPackage before reading.')
    with closing(sqlite3.connect(gpkg.as_uri()+'?mode=ro',uri=True)) as db:
        db.execute('PRAGMA trusted_schema=OFF')
        db.execute('PRAGMA query_only=ON')
        row=db.execute("select sql from sqlite_master where name=? and type='table'",(name,)).fetchone()
        require(row and row[0].lstrip().upper().startswith('CREATE TABLE'),'Expected a local table.')
        columns=[(r[1],r[2].upper()) for r in db.execute('PRAGMA table_info('+quote(name)+')')]
        require(identity in dict(columns),'Missing stable ID.')
        ids=set()
        for v, in db.execute('select '+quote(identity)+' from '+quote(name)):
            require(isinstance(v,(int,str)) and str(v).strip() and str(v) not in ids,'Missing or repeated stable ID.')
            ids.add(str(v))
        return len(ids),sha(ids),sha(columns)
def maps(project,config):
    p=Path(project).resolve(); root=p.parent
    if p.suffix.lower()=='.qgz':
        with zipfile.ZipFile(p) as z:
            items=[i for i in z.infolist() if i.filename.lower().endswith('.qgs')]
            require(len(items)==1 and items[0].file_size<32000000,'Expected a single project XML below 32 MB.')
            data=z.read(items[0])
    else:
        require(p.stat().st_size<32000000,'Project XML is too large.')
        data=p.read_bytes()
    xml=data.decode('utf-8-sig')
    require(not re.search(r'<!\s*ENTITY',xml,re.I) and '\0' not in xml,'Unsupported XML.')
    layers={}
    for v in ET.fromstring(xml).findall('./projectlayers/maplayer'):
        label=v.findtext('layername')
        require(label and label not in layers,'Use unique layer names.')
        layers[label]=v
    result=[['layer','kind','count','ids','fields','status']]
    labels=set()
    with open(config,encoding='utf-8-sig',newline='') as f:
        for row in csv.DictReader(f):
            label,kind,identity=row['layer'],row['kind'],row['id']
            require(label and label not in labels and kind in ('raster','vector','external'),'Check selection.')
            labels.add(label);v=layers.get(label);out=['','',''];state='missing'
            if v is not None:
                uri=(v.findtext('datasource') or '').strip();parts=uri.split('|')
                remote=bool(re.search(r'(^[a-z]+://|dbname=|url=|/vsi)',uri,re.I))
                if kind=='external':state='ok' if remote else 'unknown'
                elif remote:state='remote'
                elif kind!=v.get('type'):state='unsupported'
                elif not parts[0] or Path(parts[0]).is_absolute() or '\\' in parts[0]:state='outside'
                else:
                    file=(root/parts[0]).resolve()
                    if root not in file.parents:state='outside'
                    elif not file.is_file():state='missing'
                    elif kind=='raster' and len(parts)==1:
                        with file.open('rb') as raster:out=['',stream(raster,'sha256'),'']
                        state='ok'
                    elif (file.suffix.lower()=='.gpkg' and len(parts)>=2 and parts[1].startswith('layername=')
                          and parts[2:] in ([],['option:QGIS_FORCE_WAL=ON'])
                          and (v.findtext('provider') or 'ogr').strip()=='ogr' and not v.findtext('subsetString')):
                        try:
                            out=measure(file,parts[1][10:],identity)
                            state='ok'
                        except (sqlite3.Error,ValueError,OSError):state='unreadable'
                    else:state='unsupported'
            result.append([label,kind,*out,state])
    require(labels,'No layers selected.')
    return result
def media(items):
    return [['sha1','album','taken','motion']]+sorted(items)
def safe_path(n):
    return not n.startswith(('/','\\')) and '\\' not in n and '..' not in n.split('/')
def takeout(*archives):
    # Always stream each member independently. Paths can collide across series.
    items=set();limit=0
    for path in archives:
        with zipfile.ZipFile(path) as z:
            names={}
            for i in z.infolist():
                require(safe_path(i.filename),'Unexpected entry path.')
                names.setdefault(i.filename,[]).append(i)
            for i in z.infolist():
                if i.is_dir() or not i.file_size:continue
                name=i.filename
                ext=Path(name).suffix.lower()
                if ext in ('.json','.html','.txt','.csv','.ini','.xmp','.ds_store'):continue
                limit+=i.file_size
                require(i.file_size<64000000000 and limit<16000000000000,'Archive set exceeds 16 TB or individual member exceeds 64 GB.')
                with z.open(i) as fp:ident=stream(fp,'sha1')
                folder=Path(name).parent.name
                album='' if not folder or re.fullmatch('Photos from [0-9]{4}|Google Photos',folder) else folder
                when='?'
                choices=names.get(name+'.supplemental-metadata.json',[])+names.get(name+'.json',[])
                if len(choices)==1 and len(names[name])==1 and choices[0].file_size<2000000:
                    try:
                        photo=json.loads(z.read(choices[0]))
                        when=dt.datetime.fromtimestamp(int(photo['photoTakenTime']['timestamp']),dt.timezone.utc).isoformat()
                    except (ValueError,KeyError,TypeError,OverflowError,OSError):pass
                items.add((ident,album,when,'?'))
    require(items,'No media candidates found.')
    return media(items)
def immich(assets,*albums):
    def read(path):
        with open(path,encoding='utf-8-sig') as f:return json.load(f)
    def digest(row):
        s=base64.b64decode(row['checksum'],validate=True)
        require(len(s)==20,'Only base64 SHA-1 assets supported.')
        return s.hex()
    rows=read(assets)
    require(isinstance(rows,list) and rows,'Use a complete JSON array of assets.')
    by_id={r['id']:digest(r) for r in rows}
    require(len(by_id)==len(rows),'Duplicate asset IDs.')
    membership={k:set() for k in by_id}
    def album_members(path):
        # A directory holds one album header and its complete metadata-search pages.
        path=Path(path)
        if not path.is_dir():
            header=read(path)
            members=header.get('assets')
            require(isinstance(members,list),'Use an album folder for current Immich exports.')
        else:
            header=read(path/'album.json')
            require('assets' not in header and isinstance(header.get('id'),str) and header['id'].strip(),'Use one current album header.')
            require('assetCount' in header,'Album count required.')
            pages={p.name for p in path.iterdir() if p.suffix.lower()=='.json' and p.name!='album.json'}
            require(pages and pages=={str(i)+'.json' for i in range(1,len(pages)+1)},'Number pages consecutively from 1.')
            members=[];tokens=set();mode=None
            for i in range(1,len(pages)+1):
                page=read(path/(str(i)+'.json'))['assets']
                items=page['items']
                require(isinstance(items,list) and type(page.get('count')) is int and len(items)==page['count'],'Page count mismatch.')
                require('nextPage' in page and 'nextCursor' in page,'Expected Immich search pagination fields.')
                next_page,cursor=page['nextPage'],page['nextCursor']
                if i==len(pages):
                    require(next_page is None and cursor is None,'A later page is missing.')
                else:
                    require(items,'Empty intermediate page.')
                    if next_page is not None:
                        require(mode!='cursor' and next_page==str(i+1) and cursor is None,'Unexpected next page.')
                        mode='number'
                    else:
                        require(mode!='number' and isinstance(cursor,str) and cursor.strip() and cursor not in tokens,'Missing or repeated cursor.')
                        mode='cursor';tokens.add(cursor)
                members.extend(items)
        count=header.get('assetCount',len(members))
        require(type(count) is int and count==len(members),'Incomplete album membership.')
        return header,members
    names=set();album_ids=set()
    for path in albums:
        a,members=album_members(path);label=a['albumName']
        require(isinstance(label,str) and label.strip() and label not in names,'Choose unique matching album labels.')
        names.add(label)
        if 'id' in a:
            require(a['id'] not in album_ids,'Duplicate album.')
            album_ids.add(a['id'])
        seen=set()
        for item in members:
            identity=item['id']
            require(identity in by_id and identity not in seen,'Unknown or repeated asset ID in album.')
            if 'checksum' in item:require(digest(item)==by_id[identity],'Album and asset checksums disagree.')
            seen.add(identity)
            membership[identity].add(label)
    result=[]
    for r in rows:
        other=r.get('livePhotoVideoId');video=by_id.get(other,'?') if other else '-' if 'livePhotoVideoId' in r else '?'
        for album in membership[r['id']] or ['']:
            result.append((by_id[r['id']],album,r.get('fileCreatedAt') or '?',video))
    return media(result)
def simple4(a,b):
    def read(p):
        with open(p,encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f)
            field=reader.fieldnames[0]
            require(field in ('layer','sha1'),'Expected a generated inventory.')
            return field,{r[field] for r in reader}
    left,x=read(a);right,y=read(b)
    require(left==right and x,'Check the input pair.')
    return [[left,'presence']]+[[s,'source only' if s in x else 'destination only'] for s in sorted(x^y)]
if __name__=='__main__':
    try:
        op=sys.argv[1];rows={'maps':maps,'takeout':takeout,'immich':immich,'compare':simple4}[op](*sys.argv[2:])
        for row in rows[1:]:
            for value in row:
                if str(value)!='-':require(not str(value).lstrip().startswith(('=','+','-','@','＋','－','＝','＠')) and not re.search(r'[\x00-\x1f]',str(value)),'Replace unsafe spreadsheet labels with aliases.')
        csv.writer(sys.stdout).writerows(rows)
    except InventoryError as ex:
        sys.exit(str(ex))
    except Exception as ex:
        sys.exit('Could not prepare the inventory. Verify file formats and scope. '+type(ex).__name__)

