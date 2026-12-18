"""Build a local, versioned index of Phase 2 development cards only."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import importlib.util
import json
import os
import re
import sqlite3
import unicodedata
import uuid
import encoder

HERE = Path(__file__).resolve().parent
P2 = HERE.parent / "phase2"
STORE = HERE / "store"
SPACE = 384
SCHEMA = 1
STAGES = {"draft_check":{"K02","K04"}, "style":{"K01","K02","K07"}, "letter":{"K06"}}
SECTIONS = set("general abstract introduction methods results discussion conclusion caption title letter".split())
STOP = set("the a an it as of in are is be we i to this that for how can when which do with and or from by on our at its what was were should have so there then some than but does already if these those using use any my has before after both only more not during why between".split())
NOISE = set("这个 结果 怎么 如何 是否 需要 可以 我们 说明 进行 一个 研究 本文 相关 方法 保留 检查 讨论 论文 稿件 使用 可以 需要 写成 这个 这些 情况 什么 编辑 之间 要求 表达 文章 用于 可能 主要 不要".split())

def read(path):
    return path.read_text(encoding="utf-8-sig").strip()

def js(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False, separators=(",",":"))

def digest(data):
    return sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()

def require(condition, msg):
    if not condition:
        raise ValueError(msg)

def tokens(text):
    text = unicodedata.normalize("NFKC",text).lower()
    text = re.sub(r"<[^>]*>|\[[0-9,\s–-]+\]", " ", text)
    for word in re.findall(r"[a-z]+(?:\d+[a-z]*)*|[\u3400-\u9fff]+",text):
        if word.isascii():
            if len(word)>1 and word not in STOP:
                yield word
        else:
            for n in (2,3):
                for i in range(len(word)-n+1):
                    if word[i:i+n] not in NOISE:
                        yield word[i:i+n]

def passage(c):
    return " ".join(c[k] for k in ("topic","guide","example","limit"))

def lexical(c):
    return Counter(tokens(c["topic"]+" "+passage(c)))

def policy():
    v = json.loads(read(HERE/"policy.json"))
    require(set(v)=={"blocked_ids","blocked_families"}, "Unknown policy fields")
    require(all(type(a)==list and all(isinstance(k,str) and k.strip()==k and k for k in a) for a in v.values()), "Invalid blocklist")
    return v

def allowed(c, rules):
    return (c["stage"] in STAGES and c["kb"] in STAGES[c["stage"]]
            and c["section"] in SECTIONS and (c["section"]=="letter")== (c["stage"]=="letter")
            and c["platforms"]==["local_dev"] and c["scope"]=="local_only"
            and c["version"]=="1.0.0" and c["expires_on"] is None
            and all(c[k] is False for k in ("allow_training","allow_export","allow_runtime","allow_fact_transfer","revoked"))
            and c["id"] not in rules["blocked_ids"]
            and c["source_family_ids"] and not any(f.startswith("round:") or f in rules["blocked_families"] for f in c["source_family_ids"]))

def snapshot():
    name = read(P2/"CURRENT")
    require(re.fullmatch("[0-9a-f]{16}",name), "Invalid snapshot")
    return P2/"snapshots"/name

def source(check_all=False):
    root = snapshot()
    if check_all:
        spec = importlib.util.spec_from_file_location("phase2check", P2/"verify.py")
        verifier = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(verifier)
        verifier.verify(root)
    data = (root/"local/knowledge.jsonl").read_bytes()
    meta = json.loads(read(root/"manifest.json"))
    require(meta["release"]==root.name and digest(data)==meta["files"]["local/knowledge.jsonl"],"Phase 2 changed")
    rules = policy()
    state = dict(release=root.name, data=digest(data), policy=digest(js(rules)), schema=SCHEMA,
                 algorithm=digest((HERE/"catalog.py").read_bytes()), encoder=digest((HERE/"encoder.py").read_bytes()))
    cards = [json.loads(x) for x in data.decode("utf8").splitlines()]
    return state,{c["id"]:c for c in cards if allowed(c,rules)}

def read_index(store=STORE):
    ref = json.loads(read(store/"CURRENT"))
    require(re.fullmatch("[0-9a-f]{64}",ref["sha256"]), "Invalid index pointer")
    file = store/(ref["sha256"]+".sqlite")
    require(digest(file.read_bytes())==ref["sha256"],"Damaged index")
    db = sqlite3.connect(file.as_uri()+"?mode=ro", uri=True)
    try:
        state = json.loads(db.execute("SELECT value FROM metadata").fetchone()[0])
        entries = {key:(fp,Counter(json.loads(tf)),emb) for key,fp,tf,emb in db.execute("SELECT * FROM documents")}
        require(state["count"]==len(entries), "Incomplete index")
        return state, entries
    finally:
        db.close()

def build_index(state, cards, model, store=STORE, before_switch=None):
    store.mkdir(exist_ok=True)
    prev, old = read_index(store) if (store/"CURRENT").exists() else ({},{})
    changes = dict(added=sorted(cards.keys()-old.keys()), removed=sorted(old.keys()-cards.keys()),
                   changed=sorted(k for k in cards.keys() & old.keys() if cards[k]["sha256"]!=old[k][0]))
    if model:
        import onnxruntime
        import tokenizers
        import numpy
        backend = [encoder.REV,onnxruntime.__version__,tokenizers.__version__,numpy.__version__]
    else:
        backend = []
    reuse = all(prev.get(k)==state[k] for k in ("algorithm","encoder","schema")) and prev.get("backend")==backend
    target = dict(state,backend=backend,count=len(cards))
    rows = []
    reused = 0
    for key,c in sorted(cards.items()):
        if reuse and key in old and old[key][0]==c["sha256"]:
            fp, tf, vec = old[key]
            reused += 1
        else:
            fp, tf = c["sha256"], lexical(c)
            vec = model.encode(passage(c)).tobytes() if model else None
        require((len(vec)==SPACE*4 if model else vec is None) and tf, "Bad entry")
        rows.append((key,fp,js(tf),vec))
    report = dict(**changes,reused=reused,recomputed=len(rows)-reused,count=len(rows),release=state["release"],backend=backend)
    if prev==target and not any(changes.values()) and reuse:
        return report
    temp = store/(uuid.uuid4().hex+".tmp")
    db = sqlite3.connect(temp)
    try:
        with db:
            db.execute("CREATE TABLE metadata(value TEXT NOT NULL)")
            db.execute("INSERT INTO metadata VALUES (?)",(js(target),))
            db.execute("CREATE TABLE documents(id TEXT PRIMARY KEY, fingerprint TEXT NOT NULL, tf TEXT NOT NULL, embedding BLOB)")
            db.executemany("INSERT INTO documents VALUES (?,?,?,?)",rows)
        require(db.execute("PRAGMA integrity_check").fetchone()[0]=="ok", "SQLite integrity error")
        require(list(db.execute("SELECT * FROM documents ORDER BY id"))==rows,"Index write failed")
    finally:
        db.close()
    if before_switch:
        before_switch()
    seal = digest(temp.read_bytes())
    os.replace(temp,store/(seal+".sqlite"))
    pointer = store/(uuid.uuid4().hex+".json")
    pointer.write_text(js(dict(sha256=seal)),encoding="utf8")
    os.replace(pointer,store/"CURRENT")
    return report

def build(sparse=False):
    state, cards = source(check_all=True)
    model = None if sparse else encoder.Encoder()
    def guard():
        require(state==source()[0], "Source changed while building")
    return build_index(state,cards,model,before_switch=guard)

