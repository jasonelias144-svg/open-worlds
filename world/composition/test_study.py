import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile
import io

from composition_study import StudyShelf


class StudyTests(unittest.TestCase):
    def test_offline_assets_and_reading_stops(self):
        shelf = StudyShelf()
        for subject in ('music', 'writing'):
            self.assertTrue(any(i['kind'] == 'book' and i['readable'] for i in shelf.list(subject)['items']))
        for item in shelf.list()['items']:
            key = item['id']
            if item['access'] == 'link':
                self.assertTrue(item['source_url'].startswith('https://'))
                self.assertEqual(item['assets'], [])
                with self.assertRaises(ValueError):
                    shelf.read(key)
            self.assertTrue(item['rights'])
            for asset in item['assets']:
                name, data = shelf.file(key, asset['name'])
                self.assertEqual(len(data), asset['bytes'])
                self.assertTrue(name)
                if name.endswith('.pdf'):
                    self.assertTrue(data.startswith(b'%PDF'))
                if name.endswith('.epub'):
                    with ZipFile(io.BytesIO(data)) as book:
                        self.assertIsNone(book.testzip())
                if name.endswith('.mid'):
                    self.assertEqual(data[:4], b'MThd')
            for stop in item['stops']:
                r = shelf.read(key, name=stop['name'], offset=stop['offset'], limit=110)
                self.assertTrue(r['text'].strip())
        a,b,*_ = shelf.items['haydn-emperor']['stops']
        self.assertIn('Part: Violin I.', shelf.read('haydn-emperor', a['offset'])['text'][:75])
        self.assertIn('Part: Cello.', shelf.read('haydn-emperor', b['offset'])['text'][:75])
        self.assertIn('angle of vision', shelf.read('wharton-fiction', shelf.items['wharton-fiction']['stops'][1]['offset'])['text'][:75])

    def test_worked_quartet_reopens_and_reproduces_its_published_score(self):
        from composition_worlds import Studio, catalog
        shelf = StudyShelf()
        for entries in catalog().values():
            for exercise in entries:
                for source in exercise.get('study', []):
                    self.assertIn(source, shelf.items)
        lesson = shelf.read('someone-answers', limit=6000)['text']
        parts = [line for line in lesson.splitlines() if line.startswith(('Violin I:', 'Violin II:', 'Viola:', 'Cello:'))]
        self.assertEqual(len(parts), 4)
        with tempfile.TemporaryDirectory() as tmp:
            work = Studio(tmp)
            piece = work.create('music', 'string-quartet', 'Someone answers the bell', 'Tutor', 's')['id']
            for revision, part in enumerate(parts):
                progress = work.append(piece, 'Tutor',part,revision,'part'+str(revision))
            self.assertEqual(progress['music_state']['bars'], 3)
            done = Studio(tmp).finish(piece,'Tutor',4,'f')
            self.assertTrue(done['music_state']['complete'])
            for suffix in ('mid','svg'):
                self.assertEqual(work.export(piece,'score.'+suffix), shelf.file('someone-answers','bell-quartet.'+suffix)[1])
        original = shelf.file('someone-answers', 'bell-quartet.mp3')[1]
        delayed = shelf.file('someone-answers', 'bell-delayed-cello.mp3')[1]
        self.assertNotEqual(original, delayed)

    def test_paging_permissions_and_integrity(self):
        shelf = StudyShelf()
        parts, offset = [], 0
        while offset is not None:
            page = shelf.read('quartet-handoff',offset,47)
            parts.append(page['text'])
            offset = page['next_offset']
        name = shelf.items['quartet-handoff']['assets'][0]['name']
        self.assertEqual(''.join(parts), shelf.file('quartet-handoff', name)[1].decode())
        for offset, limit in [(-1, 10), (10**8,10), (0,0), (0,12001)]:
            with self.assertRaises(ValueError):
                shelf.read('quartet-handoff', offset, limit)
        with self.assertRaises(KeyError):
            shelf.file('quartet-handoff','../secrets')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/'text').write_bytes(b'original')
            row = dict(subject='music', id='demonstration', access='offline', source_url='',
                       assets=[dict(path='text',media_type='text/plain',bytes=8,
                                    sha256=hashlib.sha256(b'original').hexdigest())])
            (root/'manifest.json').write_text(json.dumps(dict(schema_version=1, items=[row])))
            local = StudyShelf([root])
            (root/'text').write_bytes(b'changed!')
            with self.assertRaises(OSError):
                local.file('demonstration','text')
