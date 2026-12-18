"""Local development retrieval. No remote service, logging of queries or automatic generation."""
from collections import Counter
from functools import lru_cache
from hashlib import sha1
import argparse
import math
import os
import sys
import json
import re
import tempfile
from pathlib import Path
import catalog as cat
from catalog import require, tokens, STAGES, SECTIONS, HERE

# Guard against misrouted logistics, correspondence and document operations.
OTHER_TASK = re.compile(
    r"欢迎词|开幕词|通知书|行程|附近|几点|去哪|哪儿|哪里(?:买|能|可以)|快递|网购|订购|采购|"
    r"充电站|充电桩|没电|充不了电|维修|退货|页边距|页眉|页脚|催审|审稿人回复|撤稿申请|"
    r"\b(?:bus|hotel|tickets?|concert|where (?:can|could)|(?:buy|order|shop for) .{0,40}online|"
    r"delivery|restaurant|repair|book a|phone call|page margins?|flight|weather)\b",re.I)
HEADERS = {
    "style":"仅供等义润色。冻结初稿的事实、条件和语气，不新增意义、机制或创新点。",
    "draft_check":"只核对当前输入的证据与术语。缺失信息列疑点，不从示例补入事实。",
    "letter":"只参考投稿信的表达功能，不补写作者信息、声明、数据或期刊承诺。"}
SKIP = {"proofread","format","response","literal"}
MODES = {"bm25","dense","hybrid"}
LIMITS = {"draft_check":360, "letter":240, "style":320}
THRESHOLD = 0.76
# Domain cue check for semantic-only queries. A generic similarity score is not evidence.
FIELD = re.compile(
    r"电池|电极|极片|电解|电压|电容|电流|容量|比能|正极|负极|离子|电化学|自放电|极化|固相|溶液|浸出|萃取|"
    r"制备|溶剂|催化|孔隙|活性|材料|界面|结构|示意图|图中|图注|图片|子图|图表|坐标|表征|误差|机理|"
    r"试剂|定量|浓度|速率|显著|性能|物理量|组装|衰减|谱峰|体系|量纲|物种|试样|对照|温度|器件|"
    r"摘要|投稿信|创新|单位|语法|稿件|前言|引言|论文|结论|证据|样品|贡献|实验|共轭|封装|表面形貌|"
    r"\b(?:electr\w+|cathode|anode|ion\w*|specie\w*|diffus\w+|charg\w+|batter\w+|capac\w+|"
    r"polymer\w*|solut\w+|mixture\w*|react\w+|fracture|strain|tensile|cell\w*|membrane\w*|separator\w*|"
    r"readership|reader\w*|paper|editor|electrolyte|solvent\w*|charge|voltage|polarization|impedance|recycl\w+|leach\w+|extract\w+|kinetic\w*|device\w*|reagent\w*|"
    r"measur\w+|evidence|mechanism\w*|innovati\w+|novelty|units?|manuscript\w*|demonstrat\w+|"
    r"abstract|synthes\w+|sample\w*|fig(?:ure)?s?|photographs?|photos?|spectr\w+|material\w*|concentrat\w+|"
    r"characteri\w+|temperatur\w+|morpholog\w+|XPS|XRD|SEM|TEM|CV|GCD|EIS|Nyquist|LIBs?)\b",re.I)


@lru_cache(maxsize=1)
def tokenizer():
    # Do not trigger an implicit tiktoken download, even on a clean machine.
    url = b"https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken"
    folder = os.getenv("TIKTOKEN_CACHE_DIR",os.getenv("DATA_GYM_CACHE_DIR",str(Path(tempfile.gettempdir())/"data-gym-cache")))
    path = Path(folder)/sha1(url).hexdigest()
    if folder and path.is_file() and cat.digest(path.read_bytes())=="446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d":
        try:
            import tiktoken
            return tiktoken.get_encoding("o200k_base")
        except ImportError:
            pass
    return None

def size(text):
    enc = tokenizer()
    return len(enc.encode_ordinary(text)) if enc else len(text.encode("utf8"))

def bm25(q,docs):
    if not docs:
        return {}
    avg = sum(map(lambda tf:tf.total(),docs.values()))/len(docs)
    df = Counter(t for tf in docs.values() for t in q if t in tf)
    scores = {}
    for k,tf in docs.items():
        score = 0
        for term in q:
            count = tf[term]
            if not count:
                continue
            idf = math.log(1+(len(docs)-df[term]+0.5)/(df[term]+0.5))
            score += idf*count*2.2/(count+1.2*(0.25+0.75*tf.total()/avg))
        if score>0:
            scores[k] = score
    return scores

def ranked(scores):
    return sorted(scores,key=lambda k:(-scores[k], k))

def read_signals():
    rules = {}
    for line in cat.read(HERE/"signals.psv").splitlines():
        if line and not line.startswith("#"):
            topic,required,regex = line.split("|",2)
            require(topic not in rules and required in ("0","1"),"Invalid signal")
            rules[topic]=(required=="1",re.compile(regex,re.I))
    return rules

def rank_pool(pool,lex,vec,mode,q,signals):
    # RRF combines the two rank orders without treating cosine as a probability.
    a = {k:i for i,k in enumerate(ranked(lex),1)}
    b = {k:i for i,k in enumerate(ranked(vec),1)}
    final = {}
    peak = max(vec.values(),default=0)
    for k,c in pool.items():
        if mode=="bm25":
            if k in lex:
                final[k] = lex[k]
            continue
        if mode=="dense":
            if vec[k]>=max(THRESHOLD,peak-0.025):
                final[k] = vec[k]
            continue
        anchor = k in signals
        if not anchor and k not in a and (vec[k]<max(THRESHOLD,peak-0.014) or b[k]>3):
            continue
        # Smooth missing lexical ranks when the two languages use different vocabularies.
        weight = min(1.0, max(lex.values(),default=0)/4.0)
        sparse = (1/(6+a[k]) if k in a else 0)
        score = 1/(6+b[k]) + weight*sparse*0.60
        if anchor:
            # Generic eligibility cues (e.g. one number with a unit) are weak
            # evidence for the main purpose of a long scientific paragraph.
            score += 0.085 if c["section"]!="general" or len(q)<90 else 0.020
        if len(q)>=90 and c["stage"]=="style" and c["section"]=="general":
            score *= 0.72
        if c["topic"].lower() in q.lower():
            score += 0.055
        if k in a:
            score += 0.025*lex[k]/max(lex.values())
        if c["section"]!="general":
            score *= 1.06
        final[k] = score
    if final and mode=="hybrid":
        # Keep a short semantic shortlist, especially for marginal queries.
        floor = max(final.values())*0.65
        final = {k:v for k,v in final.items() if v>=floor}
    return final

def block(c,full):
    s = f"- {c['topic']}｜{c['guide']} 限制：{c['limit']}"
    return s+(" 例："+c["example"] if full else "")

class Engine:
    def __init__(self):
        self.state,self.cards = cat.source()
        self.pointer = cat.read(cat.STORE/"CURRENT")
        self.meta,self.entries = cat.read_index()
        require(cat.read(cat.STORE/"CURRENT")==self.pointer, "Index changed at startup")
        require(all(self.meta.get(k)==v for k,v in self.state.items()),"Stale index. Run build")
        require(self.cards.keys()==self.entries.keys() and all(self.entries[k][0]==c["sha256"] for k,c in self.cards.items()),"Bad card index")
        self.signals = read_signals()
        self.route = cat.digest((HERE/"signals.psv").read_bytes()+(HERE/"rag.py").read_bytes())
        self.model = None
        self.failure = None

    def guard(self):
        require(self.route==cat.digest((HERE/"signals.psv").read_bytes()+(HERE/"rag.py").read_bytes()), "Routing changed. Reload")
        require(self.state==cat.source()[0] and self.pointer==cat.read(cat.STORE/"CURRENT"), "Index or policy changed. Rebuild and reload")

    def dense(self,query):
        if self.failure:
            raise ValueError(self.failure)
        if not self.meta["backend"]:
            raise ValueError("Sparse-only index")
        if self.model is None:
            import numpy
            import tokenizers
            import onnxruntime
            require(self.meta["backend"]==[cat.encoder.REV,onnxruntime.__version__,tokenizers.__version__,numpy.__version__],"Encoder version mismatch")
            self.model = cat.encoder.Encoder()
        return self.model.encode(query,query=True)

    def search(self, query, stage, section="general", mode="hybrid", budget=None,
               top_k=3, exclude_families=None, allow_fallback=True):
        self.guard()
        require(type(query)==str and len(query)<=16000,"Expected a paragraph up to 16000 characters")
        require(stage in STAGES or stage in SKIP, "Unknown stage")
        require(section in SECTIONS and mode in MODES,"Unknown section or mode")
        require(type(top_k)==int and 1<=top_k<=5,"Expected 1..5 cards")
        require(type(allow_fallback)==bool,"Invalid fallback option")
        if exclude_families is None:
            exclude_families = []
        require(type(exclude_families)==list and all(isinstance(x,str) and re.fullmatch(r"(?:paper|draft|round):[\w.-]+",x) for x in exclude_families),"Use full family IDs")
        require(budget is None or type(budget)==int and 0<=budget<=2048,"Invalid budget")
        cap = LIMITS.get(stage,0)
        budget = min(cap,cap if budget is None else budget)
        result = dict(version="phase3.1",release=self.meta["release"],index=json.loads(self.pointer)["sha256"],router=self.route,
                      stage=stage,section=section,mode=mode,requested=mode,reason="",scope="local_dev",fallback=False,
                      hits=[],context="",token_count=0,budget=budget,candidates=0,
                      counter="o200k_base" if tokenizer() else "utf8_bytes_upper_bound")
        def stop(reason):
            result["reason"]=reason
            return result
        if stage in SKIP:
            return stop("skip_task")
        if (stage=="letter") != (section=="letter"):
            return stop("incompatible_section")
        if not budget:
            return stop("zero_budget")
        if OTHER_TASK.search(query):
            return stop("outside_task")
        sections = {section,"general"}
        # Combined results/discussion prose still uses an explicit user route.
        pool = {k:c for k,c in self.cards.items() if c["stage"]==stage and c["section"] in sections
                and not set(c["source_family_ids"]+c["source_groups"]).intersection(exclude_families)}
        signals = set()
        for k,c in list(pool.items()):
            if c["origin"]=="si_heading" and not re.search(r"小标题|标题|heading|subsection|subhead",query,re.I):
                del pool[k]
                continue
            if c["topic"] in self.signals:
                strict,regex = self.signals[c["topic"]]
                if regex.search(query):
                    signals.add(k)
                elif strict:
                    del pool[k]
        result["candidates"] = len(pool)
        if not pool:
            return stop("no_permitted_cards")
        terms = sorted(set(tokens(query)))
        if not query.strip() or (not terms and not signals):
            return stop("no_terms")
        unanchored = not signals and not FIELD.search(query) and not any(t in self.entries[k][1] for t in terms for k in pool)
        if unanchored and mode=="bm25":
            return stop("outside_domain")
        lex = bm25(terms,{k:self.entries[k][1] for k in pool}) if mode!="dense" else {}
        vec = {}
        if mode!="bm25":
            try:
                v = self.dense(query)
                import numpy as np
                vec = {k:float(np.frombuffer(self.entries[k][2],dtype="<f4") @ v) for k in pool}
                require(all(math.isfinite(s) for s in vec.values()),"Invalid vector score")
            except (ImportError,OSError,ValueError,RuntimeError) as error:
                if not allow_fallback or mode=="dense":
                    raise
                self.failure = "Dense backend unavailable"
                mode = "bm25"
                result.update(mode=mode,fallback=True,warning=self.failure)
        if unanchored:
            # With no domain cue, permit only a clear semantic winner.
            order = ranked(vec)
            minimum = 0.85 if re.search(r"[\u3400-\u9fff]",query) else THRESHOLD
            if len(order)<2 or vec[order[0]]<minimum or vec[order[0]]-vec[order[1]]<0.008:
                return stop("outside_domain")
            pool = {order[0]:pool[order[0]]}
        scores = rank_pool(pool,lex,vec,mode,query,signals)
        if not scores:
            return stop("no_match")
        used = set()
        for k in ranked(scores):
            c = pool[k]
            if c["topic"] in used:
                continue
            for full in (True,False):
                candidate = (result["context"] or HEADERS[stage])+"\n"+block(c,full)
                n = size(candidate)
                if n<=budget:
                    result.update(context=candidate,token_count=n)
                    result["hits"].append(dict(id=k,kb=c["kb"],topic=c["topic"],section=c["section"],
                         source_ids=c["source_ids"],families=c["source_family_ids"],full=full,
                         score=round(scores[k],6),bm25=round(lex.get(k,0),5) if mode!="dense" else None,
                         cosine=round(vec[k],5) if vec else None))
                    used.add(c["topic"])
                    break
            if len(result["hits"])>=top_k:
                break
        self.guard()
        return stop("ok" if used else "insufficient_budget")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action",required=True)
    b = sub.add_parser("build")
    b.add_argument("--sparse",action="store_true")
    q = sub.add_parser("query")
    q.add_argument("--stage",choices=sorted(set(STAGES)|SKIP),required=True)
    q.add_argument("--section",choices=sorted(SECTIONS),default="general")
    q.add_argument("--mode",choices=sorted(MODES),default="hybrid")
    q.add_argument("--budget",type=int)
    q.add_argument("--top-k",type=int,default=3)
    q.add_argument("--exclude",dest="exclude_families",action="append")
    q.add_argument("--context-only",action="store_true")
    sub.add_parser("stdio")
    args = vars(parser.parse_args())
    action = args.pop("action")
    if action=="build":
        print(cat.js(cat.build(**args)))
        return
    engine = Engine()
    if action=="query":
        compact = args.pop("context_only")
        result = engine.search(sys.stdin.read(),**args)
        if compact and result["fallback"]:
            print(result["warning"],file=sys.stderr)
        print(result["context"] if compact else cat.js(result))
    else:
        for line in sys.stdin:
            try:
                result = engine.search(**json.loads(line))
            except (TypeError,ValueError,KeyError,AttributeError,ImportError,OSError,RuntimeError):
                result = {"error":"request_or_index_invalid","hits":[],"context":""}
            print(cat.js(result),flush=True)

if __name__=="__main__":
    main()

