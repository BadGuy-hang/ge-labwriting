"""Opt-in, local feedback escrow. No automatic import, training or text logging."""
import sys
import json
from datetime import datetime, timezone
from pathlib import Path
import catalog as cat
from rag import Engine
from catalog import require

def record(item,engine,folder=cat.HERE/"feedback"):
    require(set(item)=={"request","response","sample_sha256","rating","relevant_ids","issue"},"Unknown feedback fields")
    require(item["issue"] in ("none","wrong_section","missed","meaning_shift","off_topic","budget","wording"),"Invalid issue")
    require(item["rating"] in ("useful","mixed","irrelevant","empty"),"Invalid rating")
    request = item["request"]
    require(cat.digest(request["query"])==item["sample_sha256"], "Input fingerprint mismatch")
    r = engine.search(**request)
    require(r==item["response"],"Retrieval not reproducible with current engine")
    ids = [h["id"] for h in r["hits"]]
    relevant = item["relevant_ids"]
    require(isinstance(relevant,list) and len(set(relevant))==len(relevant) and set(relevant)<=set(ids),"Unknown feedback card")
    require(bool(ids)==(item["rating"]!="empty"),"Inconsistent rating")
    row = {k:item[k] for k in ("sample_sha256","rating","relevant_ids","issue")}
    row.update({k:r[k] for k in ("release","index","router","mode","stage","section","reason","token_count","budget")})
    row.update(hits=ids,allow_training=False,allow_export=False,status="pending_review",version=1)
    key = cat.digest(cat.js(row))
    folder.mkdir(exist_ok=True)
    row["created"]=datetime.now(timezone.utc).isoformat()
    try:
        with (folder/(key+".json")).open("x",encoding="utf8") as fp:
            fp.write(cat.js(row))
    except FileExistsError:
        return "duplicate"
    return "saved"

if __name__=="__main__":
    print(record(json.load(sys.stdin),Engine()))

