import json
import sys,pathlib,tempfile,unittest
sys.path.insert(0,str(pathlib.Path(__file__).parent.parent/"provider"))
from publishing import *
from writer_log import WriterLog
import os
from provider import handle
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
    def test_an_id_that_is_not_ours_never_reaches_the_disk(self):
        adapter=LocalFolderAdapter(self.tmp.name)
        for bad in ("../x","/etc/passwd","a"*16+"\n",None,["x"]):
            for act in (adapter.holds,adapter.retract):
                with self.assertRaises(ValueError): act(bad)
    def test_a_forged_publication_does_not_break_the_list_or_retract(self):
        forged=self.log.append({"op":"publishing.publish","source_digest":SRC,"destination":"local-folder","external_id":"../x","principal":"morgen"})
        r=self.svc.retract({"principal":"morgen","request_key":"r-f","publication_digest":forged})
        self.assertEqual(r["status"],"unknown",r)
        self.assertEqual([x["status"] for x in self.svc.list_publications()],["retraction-pending"])
    def test_retraction_takes_the_receipt_too(self):
        r=self.svc.publish(self.body,b"hello","public")
        self.svc.retract({"principal":"morgen","request_key":"r-x","publication_digest":r["act_digest"]})
        self.assertEqual(list(pathlib.Path(self.tmp.name).iterdir()),[])
    def test_each_board_has_its_own_folder(self):
        a=LocalFolderAdapter.for_board(self.tmp.name,"one")
        b=LocalFolderAdapter.for_board(self.tmp.name,"two")
        ident=a.publish(b"same",{})["external_id"]; b.publish(b"same",{})
        a.retract(ident)
        self.assertEqual((a.holds(ident),b.holds(ident)),(False,True))
        for bad in ("..","a/b","",None):
            with self.assertRaises(ValueError): LocalFolderAdapter.for_board(self.tmp.name,bad)
    def test_only_the_publishing_bridge_makes_a_publication(self):
        def record(bridge):
            return {"act_digest":"sha256:"+"d"*64,"position":1,"envelope":{"bridge":{"id":bridge},"act":{"data":{"bridge":{"publishing":{"op":"publishing.publish"}}}}}}
        class Board:
            def __init__(self,bridge): self.bridge=bridge
            def board(self,name): return self
            def acts(self): return [record(self.bridge)]
        self.assertEqual(WriterLog(Board("bridge/filing-file/1")).acts(),[])
        self.assertEqual(len(WriterLog(Board("bridge/publishing-publish/1")).acts()),1)
    def test_a_board_name_that_is_no_folder_is_answered_not_raised(self):
        os.environ["ASSEMBLE_PUBLISHING_DIR"]=self.tmp.name
        self.addCleanup(os.environ.pop,"ASSEMBLE_PUBLISHING_DIR",None)
        def away(path,body): return {"_http_status":400,"error":"no such board"}
        r=handle({"path":"/api/publishing/list","body":{"board":"../up"}},backend=away)
        self.assertEqual(r["status"],"refused",r)
    def older(self,source=SRC,words=b"older words"):
        top=LocalFolderAdapter(self.tmp.name)  # wrote at the top level
        ident=top.publish(words,{"source_digest":source})["external_id"]
        return top,ident,LocalFolderAdapter.for_board(self.tmp.name,"one")
    def test_a_copy_from_before_board_folders_is_retracted_by_its_owner(self):
        top,ident,new=self.older()
        self.assertTrue(new.holds(ident,{SRC}))
        self.assertEqual(new.retract(ident,{SRC}),"removed")
        self.assertEqual((top.holds(ident),new.holds(ident,{SRC})),(False,False))
    def test_an_older_copy_of_someone_elses_source_is_left_and_said_so(self):
        top,ident,new=self.older()
        self.assertFalse(new.holds(ident,{"sha256:"+"e"*64}))
        self.assertEqual(new.retract(ident,{"sha256:"+"e"*64}),"kept-shared")
        new.publish(b"older words",{"source_digest":"sha256:"+"e"*64})
        self.assertEqual(new.retract(ident,{"sha256:"+"e"*64}),"kept-shared")
        self.assertTrue(top.holds(ident))
    def test_an_older_copy_of_unknown_origin_is_not_called_retracted(self):
        top,ident,new=self.older()
        receipt=pathlib.Path(self.tmp.name)/f"{ident}.receipt.json"
        for damage in ("junk","[]",None):
            if damage is None: receipt.unlink()
            else: receipt.write_text(damage)
            for act in (new.holds,new.retract):
                with self.assertRaises(ValueError): act(ident,{SRC})
        self.assertTrue((pathlib.Path(self.tmp.name)/f"{ident}.md").exists())
    def test_any_of_the_boards_publications_of_a_text_owns_its_older_copy(self):
        other="sha256:"+"c"*64; self.log.seed(other)
        top,ident,new=self.older(source=other,words=b"twin words")  # receipt names the second
        svc=PublishingFiling(self.log,{"local-folder":new})
        pubs=[svc.publish({**self.body,"source_digest":src,"request_key":key},b"twin words","public")
              for src,key in ((SRC,"a"),(other,"b"))]
        states=[svc.retract({"principal":"morgen","request_key":f"r{i}","publication_digest":p["act_digest"]})["destination_state"]
                for i,p in enumerate((pubs[1],pubs[0]))]
        self.assertEqual(states,["kept-shared","removed"])
        self.assertFalse(top.holds(ident))
    def test_the_boards_own_copy_goes_even_when_the_older_one_is_unclear(self):
        top,ident,new=self.older()
        new.publish(b"older words",{"source_digest":SRC})
        (pathlib.Path(self.tmp.name)/f"{ident}.receipt.json").write_text("junk")
        with self.assertRaises(ValueError): new.retract(ident,{SRC})
        self.assertFalse((pathlib.Path(self.tmp.name)/"one"/f"{ident}.md").exists())
        self.assertTrue(top.holds(ident))
    def test_a_malformed_source_neither_breaks_the_list_nor_retraction(self):
        top,ident,new=self.older()
        receipt=pathlib.Path(self.tmp.name)/f"{ident}.receipt.json"
        receipt.write_text(json.dumps({"source_digest":["not","text"]}))
        with self.assertRaises(ValueError): new.holds(ident,{SRC})
        receipt.write_text(json.dumps({"source_digest":SRC}))
        self.assertTrue(new.holds(ident,{SRC,"junk",None}))
        svc=PublishingFiling(self.log,{"local-folder":new})
        acts={"p":{"op":"publishing.publish","destination":"local-folder","external_id":ident,"source_digest":SRC},
              "q":{"op":"publishing.publish","destination":"local-folder","external_id":ident,"source_digest":["x"]}}
        self.assertEqual(svc._sources("p",acts),{SRC})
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
