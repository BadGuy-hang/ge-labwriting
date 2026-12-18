import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import catalog as cat
import rag
import feedback

class Retrieval(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.e = rag.Engine()

    def test_router(self):
        self.assertTrue(set(self.e.signals)<=set(c["topic"] for c in self.e.cards.values()))
        for stage in rag.SKIP:
            self.assertEqual(self.e.search("电极材料",stage)["reason"],"skip_task")
        self.assertFalse(self.e.search("结构设计","style","letter")["hits"])
        self.assertFalse(self.e.search("结构设计","letter","methods")["hits"])
        for args in [dict(stage="unknown"),dict(stage="style",section="bad"),dict(stage="style",budget=-1)]:
            with self.assertRaises(ValueError):
                self.e.search("x",**args)

    def test_scopes(self):
        for stage,sec,q in [("style","methods","样品制备"),("draft_check","results","自放电静置时间"),("letter","letter","投稿信贡献")]:
            r = self.e.search(q,stage,sec)
            self.assertTrue(r["hits"])
            for hit in r["hits"]:
                self.assertIn(hit["section"],[sec,"general"])
                self.assertIn(hit["kb"],cat.STAGES[stage])
                self.assertNotIn("paper:G19",hit["families"])
                self.assertFalse(any(s.startswith("R1-") for s in hit["source_ids"]))
                self.assertNotEqual(self.e.cards[hit["id"]]["origin"],"si_heading")
            self.assertNotIn("source_ids",r["context"])
        r = self.e.search("SI 小标题 Characterization of materials","style","methods")
        self.assertTrue(any("SI Characterization" in hit["topic"] for hit in r["hits"]))

    def test_exclude(self):
        q = "样品制备"
        first = self.e.search(q,"style","methods")
        block = first["hits"][0]["families"][0]
        second = self.e.search(q,"style","methods",exclude_families=[block])
        self.assertLess(second["candidates"],first["candidates"])
        self.assertTrue(all(block not in h["families"] for h in second["hits"]))

    def test_invalid_card(self):
        c = next(iter(self.e.cards.values()))
        for bad in [dict(revoked=True),dict(allow_export=True),dict(scope="test"),dict(kb="K03"),
                    dict(source_family_ids=["round:01"]),dict(allow_runtime=True)]:
            self.assertFalse(cat.allowed(c|bad,cat.policy()))
        self.assertFalse(cat.allowed(c,cat.policy()|dict(blocked_ids=[c["id"]])))
        self.assertFalse(cat.allowed(c,cat.policy()|dict(blocked_families=c["source_family_ids"])))

    def test_budget(self):
        for cap in (0,1,50,96,180,320,500):
            r = self.e.search("为对比而制备样品","style","methods",budget=cap)
            self.assertLessEqual(r["token_count"],min(cap,320))
            self.assertEqual(rag.size(r["context"]),r["token_count"])
            for hit in r["hits"]:
                self.assertIn(self.e.cards[hit["id"]]["limit"],r["context"])
        self.assertEqual(rag.size(""),0)

    def test_no_model(self):
        e = rag.Engine()
        with patch.object(e,"dense",side_effect=ImportError("simulated")):
            r = e.search("电容的单位 F/g","draft_check")
            self.assertEqual(r["mode"],"bm25")
            self.assertTrue(r["fallback"] and r["hits"])
            with self.assertRaises(ImportError):
                e.search("电容","draft_check",mode="dense")
        with patch.object(rag,"tokenizer",return_value=None):
            self.assertEqual(rag.size("字"),3)

    def test_no_knowledge(self):
        for q in ["","  ","1234","What's the weather going to be tomorrow?"]:
            self.assertFalse(self.e.search(q,"style","abstract")["hits"])

    def test_policy_reload(self):
        with patch.object(cat,"policy",return_value=dict(blocked_ids=[next(iter(self.e.cards))],blocked_families=[])):
            with self.assertRaises(ValueError):
                self.e.search("电容","draft_check")

    def test_portable_stdio(self):
        # -S simulates a Python host without third party packages.
        line = cat.js(dict(stage="style",section="methods",query="样品制备",budget=320))
        run = subprocess.run([sys.executable,"-S","-B","-X","utf8",str(cat.HERE/"rag.py"),"stdio"],
                  input="{}\n"+line+"\n",encoding="utf8",capture_output=True,check=True)
        a,b = map(json.loads,run.stdout.splitlines())
        self.assertIn("error",a)
        self.assertEqual(b["mode"],"bm25")
        self.assertTrue(b["fallback"] and b["hits"])

    def test_index_lifecycle(self):
        model = cat.encoder.Encoder()
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            x,y,z,w = list(self.e.cards)[:4]
            cards = {k:self.e.cards[k] for k in [x,y,z]}
            def build():
                return cat.build_index(self.e.state,cards,model,store=folder)
            self.assertEqual(build()["recomputed"],3)
            self.assertEqual(build()["reused"],3)
            cards.pop(y)
            cards[w] = self.e.cards[w]
            cards[x] = cards[x] | {"guide":"新版本说明","sha256":"sample-change"}
            r = build()
            self.assertEqual([r["added"],r["removed"],r["changed"],r["reused"],r["recomputed"]],[[w],[y],[x],1,2])
            self.assertNotIn(y,cat.read_index(folder)[1])
            ref = cat.read(folder/"CURRENT")
            cards.pop(w)
            def interrupt():
                raise RuntimeError("Interrupted")
            with self.assertRaises(RuntimeError):
                cat.build_index(self.e.state,cards,model,store=folder,before_switch=interrupt)
            self.assertEqual(cat.read(folder/"CURRENT"),ref)
            self.assertIn(w,cat.read_index(folder)[1])
            db = folder/(json.loads(ref)["sha256"]+".sqlite")
            db.write_bytes(b"bad")
            with self.assertRaises(ValueError):
                cat.read_index(folder)

    def test_bridge(self):
        import bridge
        req = dict(task="manuscript_draft",query="材料形貌与结构",stage="draft_check",section="general",remaining=110)
        self.assertEqual(bridge.lookup(self.e,req | {"task":"other"})["status"],"task_not_confirmed")
        self.assertEqual(bridge.lookup(self.e,req | {"task":"cover_letter"})["context"],"")
        output=bridge.lookup(self.e,req)
        self.assertTrue(output["context"])
        self.assertLessEqual(output["tokens"],110)
        self.assertNotIn("source_ids",output)
        self.assertFalse(bridge.lookup(self.e,req|dict(remaining=0))["ids"])
        with self.assertRaises(ValueError):
            bridge.lookup(self.e,req|dict(path="invalid"))

    def test_feedback(self):
        req = dict(query="样品制备",stage="style",section="methods")
        res = self.e.search(**req)
        data = dict(request=req,response=res,relevant_ids=[res["hits"][0]["id"]],rating="useful",issue="none",sample_sha256=cat.digest(req["query"]))
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.assertEqual(feedback.record(data,self.e,folder),"saved")
            self.assertEqual(feedback.record(data,self.e,folder),"duplicate")
            text = cat.read(next(folder.glob("*.json")))
            self.assertNotIn(req["query"],text)
            self.assertFalse(json.loads(text)["allow_training"])
            with self.assertRaises(ValueError):
                feedback.record(data|dict(relevant_ids=["fake"]),self.e,folder)

if __name__=="__main__":
    unittest.main(verbosity=2)

