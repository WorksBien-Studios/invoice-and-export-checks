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
 def test_presence(self):
    p=self.p
    for name in ['one','two']:(p/name).write_text('layer,kind\n'+name+',vector\n')
    self.assertEqual(simple4(p/'one',p/'two')[1:],[['one','source only'],['two','destination only']])
if __name__=='__main__':unittest.main()
