import tempfile,blind,json
from pathlib import Path
with tempfile.TemporaryDirectory() as d:
    p=Path(d)
    (p/'fixture').write_text('synthetic input')
    x=dict(source=['测试句'],family_reviewed=True,independent_runs=True,original='fixture')
    for name in ['v112','v120']:x[name]=dict(draft=['Test 1'],final=['Test 1'],tokens=1)
    blind.save(p/'in.json',x)
    blind.pack(p/'in.json',p/'private')
    f=next(p.rglob('review.json'))
    v=json.loads(f.read_text('utf8'))
    for k in 'AB':
        v[k]['scores']={q:1 for q in blind.fields}
        v[k]['scores']['notes']='fixture'
    blind.save(f.parent/'filled.json',v)
    blind.score(f.parent/'filled.json')
    assert (f.parent/'scored.json').is_file()
    print('synthetic workflow OK')
