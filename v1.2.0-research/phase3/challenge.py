"""Additional frozen-query probes. Not a blind manuscript test."""
from catalog import read, HERE, digest, js, require
from rag import Engine
import csv
import json

def main(positive="fresh.psv", negative="misroute.psv", output="challenge.csv"):
    engine = Engine()
    metrics = json.loads(read(HERE/"metrics.json"))
    for name,fp in metrics["inputs"].items():
        require(digest((HERE/name).read_bytes())==fp,"Engine differs from recorded benchmark")
    require(metrics["index"]==json.loads(engine.pointer)["sha256"],"Index changed")
    rows = []
    for mode in ("bm25","dense","hybrid"):
        for group,filename in [("paraphrase",positive),("wrong_task",negative)]:
            ranks = []
            for i,line in enumerate(read(HERE/filename).splitlines(),1):
                stage,sec,*targets,q = line.split("|")
                gold = targets[0].split() if targets else []
                require(all(any(c["topic"]==t and c["stage"]==stage and c["section"] in {sec,"general"} for c in engine.cards.values()) for t in gold),"Unknown topic")
                r=engine.search(q,stage,sec,mode,allow_fallback=False)
                answers=[h["topic"] for h in r["hits"]]
                rank=next((n for n,t in enumerate(answers,1) if t in gold),0)
                rows.append(dict(mode=mode,group=group,case=i,query=q,expected=" / ".join(gold),returned=" / ".join(answers),rank=rank))
                ranks.append((rank,bool(answers)))
            print(mode,group,len(ranks),"first",sum(n==1 for n,_ in ranks),"hit",sum(n>0 for n,_ in ranks),"empty",sum(not found for _,found in ranks))
    with (HERE/output).open("w",encoding="utf-8-sig",newline="") as stream:
        w=csv.DictWriter(stream,fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
if __name__=="__main__":
    main()

