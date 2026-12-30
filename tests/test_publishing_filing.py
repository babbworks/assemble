import sys,pathlib,tempfile,unittest
sys.path.insert(0,str(pathlib.Path(__file__).parent.parent/"provider"))
from publishing import *
SRC="sha256:"+"a"*64
class T(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.log=MemoryLog(); self.log.seed(SRC)
        self.svc=PublishingFiling(self.log,{"local-folder":LocalFolderAdapter(self.tmp.name)})
        self.body={"principal":"morgen","request_key":"k1","source_digest":SRC,"destination":"local-folder","title":"n"}
    def test_publish_and_idempotent(self):
        r=self.svc.publish(self.body,b"hello","public"); self.assertEqual(r["status"],"accepted")
        r2=self.svc.publish(self.body,b"hello","public"); self.assertEqual(r,r2)
        self.assertEqual(len(list(pathlib.Path(self.tmp.name).glob("*.md"))),1)
    def test_private_refuses(self):
        self.assertEqual(self.svc.publish(self.body,b"x","private")["rule"],"sensitivity")
        self.assertEqual(self.svc.publish(self.body,b"x",None)["rule"],"sensitivity")
    def test_internal_public_refuses(self):
        b={**self.body,"destination":"site"}
        self.assertEqual(self.svc.publish(b,b"x","internal")["rule"],"sensitivity")
    def test_ghost_and_conflict(self):
        b={**self.body,"source_digest":"sha256:"+"b"*64}
        self.assertEqual(self.svc.publish(b,b"x","public")["rule"],"ghost-source")
        self.svc.publish(self.body,b"hello","public")
        self.assertEqual(self.svc.publish({**self.body,"title":"changed"},b"hello","public")["rule"],"idempotency-conflict")
    def test_destination_failure_unknown(self):
        class Boom:
            def identify(self,m): return "x"
            def publish(self,m,md): raise OSError("down")
        svc=PublishingFiling(self.log,{"local-folder":Boom()})
        self.assertEqual(svc.publish(self.body,b"x","public")["status"],"unknown")
    def test_a_copy_shared_with_a_live_publication_stays(self):
        other="sha256:"+"c"*64; self.log.seed(other)
        first=self.svc.publish(self.body,b"twin words","public")
        second=self.svc.publish({**self.body,"source_digest":other,"request_key":"twin-2"},b"twin words","public")
        def retract(pub,key):
            return self.svc.retract({"principal":"morgen","request_key":key,"publication_digest":pub["act_digest"]})
        self.assertEqual(retract(first,"r-a")["destination_state"],"kept-shared")
        self.assertEqual(retract(second,"r-b")["destination_state"],"removed")
    def test_retract(self):
        r=self.svc.publish(self.body,b"hello","public")
        rr=self.svc.retract({"principal":"morgen","request_key":"r1","publication_digest":r["act_digest"],"reason":"oops"})
        self.assertEqual(rr["destination_state"],"removed")
        self.assertEqual(self.svc.list_publications()[0]["status"],"retracted")
        rr2=self.svc.retract({"principal":"morgen","request_key":"r2","publication_digest":r["act_digest"]})
        self.assertEqual(rr2["rule"],"retraction-state")
    def test_filing_move_traversal(self):
        f=self.svc.file({"principal":"morgen","request_key":"f1","source_digest":SRC,"collection":"notes"})
        self.assertEqual(f["status"],"accepted")
        m=self.svc.move({"principal":"morgen","request_key":"f2","filing_digest":f["act_digest"],"to_collection":"archive"})
        self.assertEqual(self.svc.list_filings()[0]["collection"],"archive")
        bad=self.svc.file({"principal":"morgen","request_key":"f3","source_digest":SRC,"collection":"../../x"})
        self.assertEqual(bad["rule"],"collection-name")
        ghost=self.svc.file({"principal":"morgen","request_key":"f4","source_digest":"sha256:"+"c"*64,"collection":"notes"})
        self.assertEqual(ghost["rule"],"ghost-source")
if __name__=="__main__": unittest.main()
