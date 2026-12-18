"""Negative checks run on copies or in memory, without changing CURRENT."""
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from verify import verify, read, here, snapshot, load, table, check_card, sha, js, diff

root = snapshot(read(here/'CURRENT').strip())
kb = root/'local'
meta = verify(root)
cards = load(kb/'knowledge.jsonl')
ledger = {r['id']:r for r in table(root/'private/sources.csv')}
schema = json.loads(read(kb/'schema.json'))['properties']
held = json.loads(read(root/'stats.json'))['held']

class TestBoundary(unittest.TestCase):
    def reject(self, c):
        c = dict(c)
        c.pop('sha256')
        c['sha256'] = sha(js(c))
        with self.assertRaises(AssertionError):
            check_card(c,ledger,schema,held)

    def test_permission(self):
        for key in ('allow_runtime','allow_training','allow_export','allow_fact_transfer','revoked'):
            self.reject(cards[0] | {key:True})

    def test_wrong_stage(self):
        for k,stage in [('K01','draft_check'),('K04','style'),('K06','style'),('K07','letter')]:
            c = next(x for x in cards if x['kb']==k)
            self.reject(c | {'stage':stage})

    def test_sources(self):
        for q in ('R1-P05',next(q for q,r in ledger.items() if r['family']=='paper:G19')):
            r = ledger[q]
            self.reject(cards[0] | dict(source_ids=[q], source_groups=[r['group']], source_family_ids=[r['family']]))

    def test_privacy(self):
        self.reject(cards[0] | {'example':'a@example.org'})
        self.reject(cards[0] | {'before':'source'})

    def test_route(self):
        db = sqlite3.connect((kb/'knowledge.sqlite').as_uri()+'?mode=ro',uri=True)
        try:
            self.assertEqual([],db.execute('SELECT id FROM runtime').fetchall())
            hits = db.execute("SELECT payload FROM dev_draft_check WHERE kb='K04' AND topic=?",('比容量与比电容',)).fetchall()
            self.assertEqual(1,len(hits))
            example = json.loads(hits[0][0])['example']
            self.assertIn('F/g',example)
            self.assertIn('mAh/g',example)
            self.assertEqual([],db.execute("SELECT id FROM dev_style WHERE kb IN ('K03','K04','K06')").fetchall())
        finally:
            db.close()

    def test_digest(self):
        with tempfile.TemporaryDirectory() as folder:
            tmp = Path(folder)
            (tmp/'manifest.json').write_bytes((root/'manifest.json').read_bytes())
            (tmp/'stats.json').write_text('{}',encoding='utf8')
            with self.assertRaisesRegex(AssertionError,'digest'):
                verify(tmp)

    def test_increment(self):
        self.assertEqual(diff(meta,meta), dict(added=[],removed=[],changed=[]))
        a = {'cards':{'a':1,'b':2}}
        b = {'cards':{'a':3,'c':4}}
        self.assertEqual(diff(a,b), dict(added=['c'],removed=['b'],changed=['a']))

if __name__ == '__main__':
    unittest.main(verbosity=2)

