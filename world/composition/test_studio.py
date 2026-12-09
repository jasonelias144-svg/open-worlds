import hashlib
from pathlib import Path
import tempfile
import unittest

from composition_worlds import Studio, Conflict
from composition_music import EXAMPLES
from test_writing import RAIN


class SharedStudioTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.studio = Studio(self.temp.name)

    def test_two_composers_restart_and_export_repair(self):
        s=self.studio
        p=s.create('music','four-bar-theme','Return at dusk','One','create')
        self.assertEqual(s.create('music','four-bar-theme','Return at dusk','One','create')['id'],p['id'])
        motif=EXAMPLES['four-bar-theme']
        first=s.append(p['id'],'One',motif,0,'contribute')
        self.assertEqual(first['revision'],1)
        with self.assertRaises(Conflict):
            s.append(p['id'],'Two',motif,0,'new')
        with self.assertRaises(ValueError):
            s.append(p['id'],'Two','C4/1',1,'bad')
        s=Studio(self.temp.name)
        s.append(p['id'],'Two',motif,1,'contribute')
        first=s.append(p['id'],'One',motif,0,'contribute')
        self.assertEqual([r['author'] for r in first['contributions']],['One','Two'])
        with self.assertRaises(Conflict):
            s.append(p['id'],'One',motif+' ',0,'contribute')
        done=s.finish(p['id'],'Two',2,'finish')
        self.assertEqual(done['status'],'finished')
        self.assertEqual({r['name'] for r in done['files']},{'score.mid','score.svg'})
        for meta in done['files']:
            path=Path(self.temp.name)/'exports'/p['id']/meta['name']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),meta['sha256'])
            path.unlink()
        s.finish(p['id'],'Two',2,'finish')
        self.assertTrue((Path(self.temp.name)/'exports'/p['id']/'score.mid').is_file())
        from composition_export import bundle
        from zipfile import ZipFile
        package=Path(self.temp.name)/'finished.zip'
        manifest=bundle(s,package)
        with ZipFile(package) as archive:
            for entry in manifest['projects'][0]['files']:
                self.assertEqual(hashlib.sha256(archive.read(entry['path'])).hexdigest(),entry['sha256'])
        with self.assertRaises(FileExistsError):
            bundle(s,package)
        with self.assertRaises(Conflict):
            s.append(p['id'],'Three',motif,3,'late')

    def test_repair_post_commit_write_failure_and_title_bounds(self):
        from unittest.mock import patch
        s=self.studio
        with self.assertRaises(ValueError):
            s.create('music','four-bar-theme','A'*161,'One','long')
        self.assertEqual(s.list_projects(),[])
        p=s.create('music','four-bar-theme','A'*160,'One','ok')['id']
        s.append(p,'One',EXAMPLES['four-bar-theme'],0,'bars')
        with patch.object(s,'materialize',side_effect=OSError('simulated storage interruption')):
            with self.assertRaises(OSError):
                s.finish(p,'One',1,'complete')
        self.assertEqual(s.project(p)['status'],'finished')
        self.assertFalse((s.exports/p/'score.mid').exists())
        recovered=Studio(self.temp.name)
        meta=recovered.finish(p,'One',1,'complete')
        self.assertEqual(meta['revision'],2)
        self.assertEqual((s.exports/p/'score.mid').read_bytes(),s.export(p,'score.mid'))

    def test_http_response_is_sent_after_releasing_the_edition(self):
        from contextlib import contextmanager
        from types import SimpleNamespace
        from composition_desk import Desk

        locked = []
        @contextmanager
        def guard():
            locked.append(True)
            try:
                yield
            finally:
                locked.pop()

        handler = object.__new__(Desk)
        handler.server = SimpleNamespace(studio=self.studio, actor='One', write_window=guard)
        responses = []
        def receive(value):
            self.assertFalse(locked)
            responses.append(value)
        handler.send_obj = receive
        handler.write_route('/api/create', dict(kind='music', challenge_id='four-bar-theme', title='Rounds', request_id='new'))
        project = responses[-1]['id']
        handler.write_route('/api/append', dict(id=project, body=EXAMPLES['four-bar-theme'], expected_revision=0, request_id='bars'))
        handler.write_route('/api/finish', dict(id=project, expected_revision=1, request_id='end'))
        self.assertEqual(responses[-1]['status'], 'finished')

    def test_shared_code_draft_and_failed_finish(self):
        s=self.studio
        p=s.create('code','rain-gauge','Measuring rain','One','a')['id']
        first=s.append(p,'One',RAIN[0],0,'b')
        self.assertIn('def rain(', first['current_source'])
        with self.assertRaises(ValueError):
            s.finish(p,'One',1,'finish')
        self.assertEqual(s.project(p)['status'],'draft')
        second=s.append(p,'Two',RAIN[1],1,'c')
        self.assertIn('def rain_total',second['current_source'])
        self.assertIn('def rain(',second['current_source'])
        with self.assertRaises(ValueError):
            s.export(p,'../outside')
        self.assertIn(b'def rain_total',s.export(p,'solution.py'))
        self.assertTrue(s.finish(p,'Two',2,'finish')['files'])

if __name__ == '__main__':
    unittest.main()
