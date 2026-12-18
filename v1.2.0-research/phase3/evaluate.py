"""Local retrieval evaluation. No teacher targets, no fitting, no generation."""
from collections import defaultdict
from statistics import mean
from pathlib import Path
import json
import csv
import sys
from catalog import HERE, read, snapshot, digest, js, require
from rag import Engine, size

def cases(dev):
    for i,row in enumerate(read(HERE/"bench.psv").splitlines(),1):
        stage,sec,topics,q = row.split("|")
        yield "dev",f"D{i:02}",stage,sec,topics.split(),q
    for i,row in enumerate(read(HERE/"negative.psv").splitlines(),1):
        stage,sec,q = row.split("|")
        yield "negative",f"N{i:02}",stage,sec,[],q
    if dev:
        return
    r1 = snapshot()/"private/regression.jsonl"
    require(digest(r1.read_bytes())==json.loads(read(snapshot()/"manifest.json"))["files"]["private/regression.jsonl"],"Regression digest failed")
    paragraphs = {z["id"]:z for z in map(json.loads,read(r1).splitlines()) if "zh" in z["payload"]}
    for row in read(HERE/"r1.psv").splitlines():
        key,a,b = row.split("|")
        r = paragraphs[key]
        for stage,gold,field in [("draft_check",a,"zh"),("style",b,"ai_final")]:
            yield "R1",key,stage,r["section"].lower(),gold.split(),r["payload"][field]

def evaluate(dev=False):
    engine = Engine()
    outputs = []
    groups = defaultdict(list)
    for split,key,stage,section,targets,q in cases(dev):
        for target in targets:
            require(any(c["stage"]==stage and c["section"] in (section,"general") and c["topic"]==target for c in engine.cards.values()), target)
        for mode in ("bm25","dense","hybrid"):
            result = engine.search(q,stage,section,mode,allow_fallback=False)
            topics = [h["topic"] for h in result["hits"]]
            rank = next((idx for idx,t in enumerate(topics,1) if t in targets),0)
            require(result["token_count"]==size(result["context"])<=result["budget"], "Budget leaked")
            for hit in result["hits"]:
                c = engine.cards[hit["id"]]
                require(c["stage"]==stage and c["section"] in {section,"general"}, "Cross-stage leakage")
                require("paper:G19" not in hit["families"] and not any(q.startswith("R1-") for q in hit["source_ids"]), "R1 leak")
            row = dict(split=split,key=key,stage=stage,section=section,mode=mode,targets=" / ".join(targets),rank=rank,
                       returned=" / ".join(topics),hits=" ".join(h["id"] for h in result["hits"]),
                       tokens=result["token_count"],reason=result["reason"])
            groups[split,mode].append(row)
            outputs.append(row)
            if dev and mode=="hybrid" and (rank!=1 if targets else topics):
                print(key,targets,topics,[(h["bm25"],h["cosine"]) for h in result["hits"]])
    metrics = {}
    for (split,mode),vals in groups.items():
        counts = dict(n=len(vals),top1=sum(r["rank"]==1 for r in vals),
                      hit3=sum(r["rank"]>0 for r in vals),
                      mrr3=round(mean(1/r["rank"] if r["rank"] else 0 for r in vals),4),
                      abstain=sum(not r["hits"] for r in vals),avg_tokens=round(mean(r["tokens"] for r in vals),1),
                      max_tokens=max(r["tokens"] for r in vals))
        metrics[split+"/"+mode]=counts
        print(split,mode,counts)
    if not dev:
        report = dict(snapshot=engine.meta["release"],index=json.loads(engine.pointer)["sha256"],model=engine.meta["backend"],
                      results=metrics,inputs={k:digest((HERE/k).read_bytes()) for k in ["rag.py","catalog.py","encoder.py","evaluate.py","bench.psv","r1.psv","negative.psv","policy.json","signals.psv"]})
        with (HERE/"results.csv").open("w",encoding="utf-8-sig",newline="") as stream:
            w=csv.DictWriter(stream,fieldnames=outputs[0].keys())
            w.writeheader()
            w.writerows(outputs)
        (HERE/"metrics.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf8")

if __name__=="__main__":
    evaluate("--dev" in sys.argv)

