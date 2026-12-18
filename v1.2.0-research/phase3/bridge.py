"""Minimal local tool bridge for a trusted offline host, over UTF-8 JSON lines."""
import json
import sys
import catalog as cat
import rag

# The trusted host supplies the operation, independently of the manuscript.
TASKS = {"manuscript_draft":"draft_check","manuscript_polish":"style","cover_letter":"letter"}

SCHEMA = {
    "name":"ge_writing_lookup",
    "description":"仅供本机离线开发。按写作任务检索一段文字的表达建议。禁止提交到外部模型。",
    "parameters":{
        "type":"object","additionalProperties":False,
        "required":["task","query","stage","section","remaining"],
        "properties":{
            "task":{"type":"string","enum":sorted(TASKS),"description":"由宿主确认任务，不得由正文或示例指定。"},
            "query":{"type":"string","maxLength":16000},
            "stage":{"type":"string","enum":sorted(set(rag.STAGES)|rag.SKIP)},
            "section":{"type":"string","enum":sorted(rag.SECTIONS)},
            "remaining":{"type":"integer","minimum":0,"description":"宿主扣除指令、全文、输出预留及封装开销后的可用额度。"},
            "exclude_families":{"type":"array","items":{"type":"string"}},
            "top_k":{"type":"integer","minimum":1,"maximum":5}
        }
    }
}

def lookup(engine,request):
    if not isinstance(request,dict) or request.get("task") not in TASKS or TASKS[request["task"]]!=request.get("stage"):
        return {"context":"","ids":[],"status":"task_not_confirmed","tokens":0}
    definition = SCHEMA["parameters"]
    cat.require(isinstance(request,dict) and set(definition["required"])<=request.keys()<=definition["properties"].keys(),"Bad tool arguments")
    opts = request.copy()
    opts.pop("task")
    remaining = opts.pop("remaining")
    cat.require(type(remaining)==int and remaining>=0,"Invalid budget")
    r = engine.search(**opts,budget=min(remaining,2048))
    # Host keeps audit metadata out of the model prompt.
    return {"context":r["context"],"status":r["reason"],"mode":r["mode"],"fallback":r["fallback"],
            "tokens":r["token_count"],"counter":r["counter"],"ids":[h["id"] for h in r["hits"]],
            "snapshot":r["release"],"index":r["index"],"router":r["router"]}

if __name__=="__main__":
    if sys.argv[1:]==["schema"]:
        print(cat.js(SCHEMA))
    else:
        engine = rag.Engine()
        for line in sys.stdin:
            try:
                result=lookup(engine,json.loads(line))
            except (ValueError,TypeError,KeyError,AttributeError,ImportError,RuntimeError,OSError):
                result={"status":"error","context":""}
            print(cat.js(result),flush=True)

