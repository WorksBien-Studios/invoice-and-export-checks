import unittest,zipfile,sqlite3,tempfile,base64,json,hashlib
from pathlib import Path
from inventory import maps,takeout,immich,simple4
class Inventory(unittest.TestCase):
 def setUp(self):
    self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name)
 def test_paths(self):
    p=self.p
    (p/'layers.csv').write_text('layer,kind,id\nSites,vector,code\n')
    def layer(ref):
        (p/'copy.qgs').write_text('<qgis><projectlayers><maplayer type="vector"><layername>Sites</layername><datasource>'+ref+'|layername=t</datasource></maplayer></projectlayers></qgis>')
        return maps(p/'copy.qgs',p/'layers.csv')[1]
    self.assertEqual(layer('../a.gpkg')[-1],'outside')
    self.assertEqual(layer('./a.gpkg')[-1],'missing')
    db=sqlite3.connect(p/'a.gpkg')
    db.execute('create table t(code text primary key)')
    db.executemany('insert into t values(?)',[(str(i),) for i in range(2136)])
    db.commit();db.close()
    first=layer('./a.gpkg')
    self.assertEqual(first[2],2136)
    db=sqlite3.connect(p/'a.gpkg')
    db.execute("update t set code='new' where code='0'")
    db.commit();db.close()
    second=layer('./a.gpkg')
    self.assertEqual(second[2],first[2]);self.assertNotEqual(second[3],first[3])
 def test_two_series(self):
    p=self.p
    for i in ('a','b'):
        with zipfile.ZipFile(p/(i+'.zip'),'w') as z:z.writestr('Photos from 2025/photo.jpg',i)
    self.assertEqual(len(takeout(p/'a.zip',p/'b.zip')),3)
 def test_immich(self):
    p=self.p;h=hashlib.sha1(b'fixture')
    (p/'a.json').write_text(json.dumps([dict(id='x',checksum=base64.b64encode(h.digest()).decode(),livePhotoVideoId=None)]))
    (p/'b.json').write_text(json.dumps(dict(albumName='A',assets=[dict(id='x')])))
    self.assertEqual(immich(p/'a.json',p/'b.json')[1],(h.hexdigest(),'A','?','-'))
 def test_qgis_offline_uri(self):
    p=self.p
    (p/'select.csv').write_text('layer,kind,id\nSites,vector,code\n')
    db=sqlite3.connect(p/'layer.gpkg');db.execute('create table t(code text primary key)')
    db.execute("insert into t values('A')");db.commit();db.close()
    def get(options='',provider='ogr',subset=''):
        xml=('<qgis><projectlayers><maplayer type="vector"><layername>Sites</layername>'
             '<datasource>./layer.gpkg|layername=t'+options+'</datasource><provider>'+provider+
             '</provider><subsetString>'+subset+'</subsetString></maplayer></projectlayers></qgis>')
        with zipfile.ZipFile(p/'field.qgz','w') as z:z.writestr('field.qgs',xml)
        return maps(p/'field.qgz',p/'select.csv')[1]
    wal='|option:QGIS_FORCE_WAL=ON'
    original=get()
    self.assertEqual(original[-1],'ok')
    self.assertEqual(get(wal),original)
    for bad in ('|subset=1',wal+'|other=1','|option:QGIS_FORCE_WAL=OFF',wal+wal):
        self.assertEqual(get(bad)[-1],'unsupported')
    self.assertEqual(get(wal,provider='postgres')[-1],'unsupported')
    self.assertEqual(get(wal,subset='code=1')[-1],'unsupported')
    (p/'layer.gpkg-wal').write_bytes(b'fixture')
    self.assertEqual(get(wal)[-1],'unreadable')
 def test_current_album_pages(self):
    p=self.p;d=p/'trip';d.mkdir();assets=p/'assets.json'
    def write(name,value):(d/name).write_text(json.dumps(value))
    def row(name):return {'id':name,'checksum':base64.b64encode(hashlib.sha1(name.encode()).digest()).decode(),'livePhotoVideoId':None}
    a,b=row('a'),row('b')
    assets.write_text(json.dumps([a,b]))
    def header(n):return {'albumName':'Trip','assetCount':n,'id':'trip'}
    def page(items,cursor=None,number=None):
        return {'assets':{'items':items,'count':len(items),'nextPage':number,'nextCursor':cursor}}
    def valid():
        write('album.json',header(2));write('1.json',page([a],cursor='next'));write('2.json',page([b]))
    valid()
    result=immich(assets,d)
    self.assertEqual([r[1] for r in result[1:]],['Trip','Trip'])
    write('1.json',page([a],number='2'))
    self.assertEqual(immich(assets,d),result)
    for name,bad in [('album.json',header(3)),('album.json',header(True)),('1.json',page([a])),
      ('1.json',page([a],number='3')),('1.json',page([a],cursor='a',number='2')),
      ('2.json',page([b],cursor='later')),('2.json',page([a])),('2.json',page([row('x')])),
      ('2.json',page([dict(b,checksum=a['checksum'])])),('1.json',page([],cursor='n')),
      ('2.json',{'assets':dict(page([b])['assets'],count=0)}),('2.json',{'assets':{'count':1,'items':[b]}})]:
        valid();write(name,bad)
        with self.assertRaises(ValueError):immich(assets,d)
    valid()
    with self.assertRaises(ValueError):immich(assets,d,d)
    with self.assertRaises(ValueError):immich(assets,d/'album.json')
    (d/'1.json').unlink()
    with self.assertRaises(ValueError):immich(assets,d)
    (d/'2.json').unlink();write('album.json',header(0))
    with self.assertRaises(ValueError):immich(assets,d)
    write('1.json',page([]))
    self.assertEqual([r[1] for r in immich(assets,d)[1:]],['',''])
 def test_presence(self):
    p=self.p
    for name in ['one','two']:(p/name).write_text('layer,kind\n'+name+',vector\n')
    self.assertEqual(simple4(p/'one',p/'two')[1:],[['one','source only'],['two','destination only']])
if __name__=='__main__':unittest.main()
