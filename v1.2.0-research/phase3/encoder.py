"""Pinned local multilingual E5. Only the explicit fetch command accesses the network."""
from pathlib import Path
from hashlib import sha256
import os
import sys

HERE = Path(__file__).resolve().parent
DIRECTORY = HERE / "models"
REV = "614241f622f53c4eeff9890bdc4f31cfecc418b3"
FILES = {
    "tokenizer.json": (17082730, "0b44a9d7b51c3c62626640cda0e2c2f70fdacdc25bbbd68038369d14ebdf4c39"),
    "model_qint8_avx512_vnni.onnx": (118346824, "dd476dd0c2514e9b9be83aeb3853fac0763e0bdf4a71645407587d77c48a2d88"),
}

def valid(path, name):
    size, digest = FILES[name]
    return path.is_file() and path.stat().st_size == size and sha256(path.read_bytes()).hexdigest() == digest

def fetch():
    import requests
    DIRECTORY.mkdir(exist_ok=True)
    for name in FILES:
        path = DIRECTORY / name
        if valid(path, name):
            continue
        dest = path.with_suffix(".part")
        if dest.exists() and dest.stat().st_size >= FILES[name][0]:
            raise ValueError("Check existing partial file: " + name)
        start = dest.stat().st_size if dest.exists() else 0
        url = f"https://huggingface.co/intfloat/multilingual-e5-small/resolve/{REV}/onnx/{name}"
        with requests.get(url, headers={"Range": f"bytes={start}-"}, stream=True, timeout=(15,60)) as res:
            if res.status_code not in (200,206):
                raise RuntimeError((name,res.status_code))
            with dest.open("ab" if res.status_code == 206 else "wb") as out:
                for part in res.iter_content(1024*256):
                    out.write(part)
        if not valid(dest, name):
            raise ValueError((name, dest.stat().st_size))
        os.replace(dest, path)
        print("Verified", name, flush=True)

class Encoder:
    def __init__(self):
        from tokenizers import Tokenizer
        import onnxruntime as ort
        for name in FILES:
            if not valid(DIRECTORY / name, name):
                raise ValueError("Missing or invalid local model: "+name)
        self.tok = Tokenizer.from_file(str(DIRECTORY / "tokenizer.json"))
        self.tok.enable_truncation(max_length=512)
        self.tok.no_padding()
        cfg = ort.SessionOptions()
        cfg.intra_op_num_threads = 3
        cfg.inter_op_num_threads = 1
        self.session = ort.InferenceSession(str(DIRECTORY / list(FILES)[1]), cfg, providers=["CPUExecutionProvider"])

    def encode(self, text, query=False):
        import numpy as np
        data = self.tok.encode(("query: " if query else "passage: ") + text)
        values = dict(input_ids=data.ids, attention_mask=data.attention_mask, token_type_ids=data.type_ids)
        args = {i.name: np.asarray([values[i.name]],dtype=np.int64) for i in self.session.get_inputs()}
        features = self.session.run(None,args)[0][0]
        v = features.mean(axis=0)
        if v.shape != (384,) or not np.isfinite(v).all() or np.linalg.norm(v)==0:
            raise ValueError("Unexpected embedding")
        return (v / np.linalg.norm(v)).astype("<f4")

if __name__ == "__main__":
    if sys.argv[1:] == ["fetch"]:
        fetch()
    print("Embedding",Encoder().encode("测试",True).shape)

