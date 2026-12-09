"""Local books, scores and worked lessons that residents can consult while drafting."""
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
from urllib.parse import urlsplit


def is_text(asset):
    return asset['media_type'].split(';', 1)[0].startswith('text/') or Path(asset['name']).suffix in ('.ly', '.abc', '.mei', '.musicxml')


class StudyShelf:
    def __init__(self, roots=None):
        base = Path(__file__).resolve().parent
        self.items = {}
        self.paths = {}
        guides = {}
        for directory in (roots if roots is not None else [base/'study_lessons', base/'study_materials']):
            root = Path(directory).resolve(strict=True)
            manifest = json.loads((root/'manifest.json').read_text(encoding='utf-8'))
            guide = root / 'reading_stops.json'
            if guide.is_file():
                guides.update(json.loads(guide.read_text(encoding='utf-8')))
            if manifest.get('schema_version') != 1:
                raise ValueError('Unknown study shelf format.')
            for source in manifest['items']:
                item = dict(source)
                key = item['id']
                if key in self.items:
                    raise ValueError('Duplicate study item: ' + key)
                if item['source_url'] and urlsplit(item['source_url']).scheme != 'https':
                    raise ValueError('Study sources must use HTTPS.')
                item.setdefault('kind', 'book' if item['access'] == 'offline' else 'reference')
                assets = []
                for data in item['assets']:
                    raw = Path(data['path'])
                    path = (root / raw).resolve(strict=True)
                    if raw.is_absolute() or root not in path.parents or not path.is_file():
                        raise ValueError('Invalid study material path.')
                    name = raw.as_posix()
                    if (key, name) in self.paths:
                        raise ValueError('Duplicate asset name in study item.')
                    self.paths[key, name] = (path, data['bytes'], data['sha256'])
                    asset = dict(name=name, media_type=data['media_type'], bytes=data['bytes'])
                    asset['readable'] = is_text(asset)
                    assets.append(asset)
                item['assets'] = assets
                item['readable'] = any(a['readable'] for a in assets)
                item['stops'] = []
                self.items[key] = item
        for key, stops in guides.items():
            item = self.items.get(key)
            if item is None:
                continue
            name = next(a['name'] for a in item['assets'] if a['readable'])
            text = self._text(key, name)
            for stop in stops:
                offset = text.index(stop['anchor'])
                item['stops'].append(dict(label=stop['label'], offset=offset, name=name))

    def list(self, subject=None):
        if subject not in (None, 'music', 'writing'):
            raise ValueError('Choose the music or writing shelf.')
        return {'items': [x for x in self.items.values() if subject is None or x['subject'] == subject]}

    def file(self, key, name):
        path, length, expected = self.paths[key, name]
        data = path.read_bytes()
        if len(data) != length or sha256(data).hexdigest() != expected:
            raise OSError('Study material integrity check failed.')
        return path.name, data

    @lru_cache(maxsize=12)
    def _text(self, key, name):
        return self.file(key, name)[1].decode('utf-8-sig')

    def read(self, key, offset=0, limit=1600, name=None):
        item = self.items[key]
        readable = [a['name'] for a in item['assets'] if a['readable']]
        if not readable:
            raise ValueError('This item is available by its source link or file download.')
        if name is None:
            name = readable[0]
        if name not in readable:
            raise KeyError('Unknown readable study file.')
        if type(offset) is not int or offset < 0 or type(limit) is not int or not 1 <= limit <= 12000:
            raise ValueError('Use a nonnegative offset and a page size between 1 and 12000.')
        text = self._text(key, name)
        if offset > len(text):
            raise ValueError('That offset is past the end of the text.')
        end = min(offset + limit, len(text))
        return dict(id=key, title=item['title'], name=name, text=text[offset:end], offset=offset,
                    total=len(text), next_offset=end if end < len(text) else None)
