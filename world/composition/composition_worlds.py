"""Collaborative worktables. Store each revision and its completed exports atomically."""
from contextlib import closing
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import os
import sqlite3
import tempfile
import uuid

import composition_music as music
import composition_writing as writing


class Conflict(ValueError):
    """An edit would overwrite another contribution or reuse a different request."""


def clean(value, label, limit):
    if not isinstance(value, str) or not value.strip() or len(value) > limit or "\0" in value:
        raise ValueError(f"{label} must contain 1 to {limit} characters.")
    return value.strip()


def digest(data):
    return sha256(data).hexdigest()


def catalog():
    music_order = ('open-score', 'happy-music', 'sad-music', 'chosen-mood', 'string-quartet',
                   'four-bar-theme', 'question-answer', 'rhythmic-variation')
    shelves = {
        'string-quartet': ['quartet-handoff', 'someone-answers', 'haydn-emperor'],
        'field-guide': ['useful-guide', 'wharton-fiction'],
        'two-perspectives': ['two-witnesses', 'wharton-fiction', 'stockton-lady-tiger'],
        'verse-cycle': ['useful-guide', 'two-witnesses'],
    }
    music_menu = [dict(id=key, title=music.TITLES[key], brief=music.CHALLENGES[key],
                       starter=music.EXAMPLES[key], extension='mid',
                       study=shelves.get(key, ['first-melodies', 'goetschius-form']))
                  for key in music_order]
    text_menu = [dict(entry, study=shelves[entry['id']]) for entry in writing.challenges('text')]
    return {'music': music_menu, 'text': text_menu, 'code': writing.challenges('code')}


def render(kind, challenge, title, bodies, *, complete):
    if kind == 'music':
        if not bodies:
            raise ValueError('Add music before exporting the score.')
        rendered = music.render(title, bodies, challenge=challenge, complete=complete)
        return {'score.' + suffix: data for suffix, data in rendered.items()}
    function = writing.compose if complete else writing.export_draft
    return function(kind, challenge, bodies, title=title)


class Studio:
    """The caller supplies authenticated author identities. Every project is shared in its room."""
    def __init__(self, directory, *, commit_check=None):
        self.commit_check = commit_check
        self.root = Path(directory)
        self.root.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.db = self.root / 'works.sqlite'
        self.exports = self.root / 'exports'
        with closing(self.connect()) as conn:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS projects(
                    id TEXT PRIMARY KEY, kind TEXT NOT NULL, challenge_id TEXT NOT NULL,
                    title TEXT NOT NULL, founder TEXT NOT NULL, revision INTEGER NOT NULL,
                    status TEXT NOT NULL, created TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS edits(
                    project TEXT NOT NULL REFERENCES projects(id), revision INTEGER NOT NULL,
                    author TEXT NOT NULL, body TEXT NOT NULL, PRIMARY KEY(project, revision));
                CREATE TABLE IF NOT EXISTS files(
                    project TEXT NOT NULL REFERENCES projects(id), name TEXT NOT NULL,
                    content BLOB NOT NULL, sha256 TEXT NOT NULL, revision INTEGER NOT NULL,
                    PRIMARY KEY(project, name));
                CREATE TABLE IF NOT EXISTS requests(
                    actor TEXT NOT NULL, token TEXT NOT NULL, signature TEXT NOT NULL,
                    project TEXT NOT NULL REFERENCES projects(id), PRIMARY KEY(actor, token));
            """)

    def connect(self):
        conn = sqlite3.connect(self.db, timeout=15)
        conn.row_factory = sqlite3.Row
        conn.execute('PRAGMA foreign_keys=ON')
        return conn

    @staticmethod
    def catalog():
        return catalog()

    @staticmethod
    def _project(conn, project):
        row = conn.execute('SELECT * FROM projects WHERE id=?', (project,)).fetchone()
        if row is None:
            raise KeyError('Project not found.')
        return dict(row)

    def project(self, project_id):
        with closing(self.connect()) as conn:
            conn.execute('BEGIN')
            row = self._project(conn, project_id)
            row['contributions'] = [dict(r) for r in conn.execute(
                'SELECT revision,author,body FROM edits WHERE project=? ORDER BY revision', (project_id,))]
            row['files'] = [dict(r) for r in conn.execute(
                'SELECT name,sha256,length(content) AS bytes,revision FROM files WHERE project=? ORDER BY name', (project_id,))]
            if row['kind'] == 'music':
                row['music_state'] = music.assess(row['challenge_id'], [e['body'] for e in row['contributions']])
            if row['kind'] == 'code':
                parts = [r['body'] for r in row['contributions']]
                row['current_source'] = (writing.export_draft('code', row['challenge_id'], parts)['solution.py']
                                         .decode('utf-8').removeprefix('# coding: utf-8\n\n')) if parts else ''
            return row

    def list_projects(self, kind=None):
        if kind is not None and kind not in ('music','text','code'):
            raise ValueError('Unknown room.')
        with closing(self.connect()) as conn:
            return [dict(r) for r in conn.execute(
                'SELECT * FROM projects WHERE (? IS NULL OR kind=?) ORDER BY created DESC,id', (kind, kind))]

    def _write(self, actor, token, operation, data):
        actor = clean(actor, 'Author', 120)
        token = clean(token, 'Request ID', 220)
        signature = digest(json.dumps([operation, data], ensure_ascii=False, separators=(',', ':')).encode())
        with closing(self.connect()) as conn, conn:
            conn.execute('BEGIN IMMEDIATE')
            receipt = conn.execute('SELECT signature,project FROM requests WHERE actor=? AND token=?',
                                   (actor, token)).fetchone()
            if receipt:
                if receipt['signature'] != signature:
                    raise Conflict('That request ID was already used for a different edit.')
                project_id = receipt['project']
            elif operation == 'create':
                kind, challenge, title = data
                if challenge not in {r['id'] for r in catalog().get(kind, [])}:
                    raise ValueError('Choose an exercise from this room.')
                title = clean(title, 'Title', 180)
                if not title.isprintable() or (kind == 'music' and len(title) > 160):
                    raise ValueError('Use a printable single-line title (up to 160 characters for scores).')
                project_id = uuid.uuid4().hex[:24]
                conn.execute("INSERT INTO projects VALUES(?,?,?,?,?,0,'draft',?)", (
                    project_id, kind, challenge, title, actor, datetime.now(timezone.utc).isoformat()))
            else:
                project_id, expected, *change = data
                row = self._project(conn, project_id)
                if type(expected) is not int or expected != row['revision'] or row['status'] != 'draft':
                    raise Conflict('The project has changed. Reopen it before editing.')
                kind, challenge = row['kind'], row['challenge_id']
                if operation == 'append':
                    body = clean(change[0], 'Contribution', 16000)
                    if expected >= 128:
                        raise ValueError('This volume has 128 contributions. Start a sequel.')
                    if kind == 'music':
                        body = music.validate_contribution(challenge, body)
                    else:
                        body = writing.validate_contribution(kind, challenge, body)
                    if kind in ('code', 'music'):
                        prior = [r[0] for r in conn.execute(
                            'SELECT body FROM edits WHERE project=? ORDER BY revision', (project_id,))]
                        if kind == 'music':
                            music.assess(challenge, prior + [body])
                        else:
                            writing.export_draft(kind, challenge, prior + [body])
                    conn.execute('INSERT INTO edits VALUES(?,?,?,?)', (project_id, expected+1, actor, body))
                    conn.execute('UPDATE projects SET revision=? WHERE id=?', (expected+1, project_id))
                elif operation == 'finish':
                    bodies = [r[0] for r in conn.execute(
                        'SELECT body FROM edits WHERE project=? ORDER BY revision', (project_id,))]
                    if not bodies:
                        raise ValueError('Add a contribution before finishing.')
                    outputs = render(kind, challenge, row['title'], bodies, complete=True)
                    for name, content in outputs.items():
                        conn.execute('INSERT INTO files VALUES(?,?,?,?,?)', (
                            project_id, name, content, digest(content), expected+1))
                    conn.execute("UPDATE projects SET revision=?,status='finished' WHERE id=?",
                                 (expected+1, project_id))
                else:
                    raise ValueError('Unknown operation.')
            if not receipt:
                conn.execute('INSERT INTO requests VALUES(?,?,?,?)', (actor, token, signature, project_id))
            if self.commit_check is not None:
                self.commit_check()
        if operation == 'finish':
            self.materialize(project_id, self.exports / project_id)
        return self.project(project_id)

    def create(self, kind, challenge_id, title, actor, request_id):
        return self._write(actor, request_id, 'create', [kind, challenge_id, title])

    def append(self, project_id, actor, body, expected_revision, request_id):
        return self._write(actor, request_id, 'append', [project_id, expected_revision, body])

    def finish(self, project_id, actor, expected_revision, request_id):
        return self._write(actor, request_id, 'finish', [project_id, expected_revision])

    def _finished_files(self, project_id):
        with closing(self.connect()) as conn:
            if self._project(conn, project_id)['status'] != 'finished':
                raise Conflict('The work is still a draft.')
            result = {}
            for name, content, checksum in conn.execute(
                    'SELECT name,content,sha256 FROM files WHERE project=? ORDER BY name', (project_id,)):
                if digest(content) != checksum or name != Path(name).name:
                    raise ValueError('Stored export failed its integrity check.')
                result[name] = content
            return result

    def files(self, project_id):
        p = self.project(project_id)
        if p['status'] == 'finished':
            return self._finished_files(project_id)
        return render(p['kind'], p['challenge_id'], p['title'], [r['body'] for r in p['contributions']], complete=False)

    def export(self, project_id, filename):
        if filename != Path(filename).name:
            raise ValueError('Invalid export name.')
        return self.files(project_id)[filename]

    def materialize(self, project_id, directory):
        outputs = self._finished_files(project_id)
        dest = Path(directory)
        dest.mkdir(mode=0o700, parents=True, exist_ok=True)
        for name, data in outputs.items():
            path = dest / name
            if path.is_file() and digest(path.read_bytes()) == digest(data):
                continue
            with tempfile.NamedTemporaryFile(dir=dest, delete=False) as output:
                temporary = Path(output.name)
                try:
                    output.write(data)
                    output.flush()
                    os.fsync(output.fileno())
                    os.replace(temporary, path)
                finally:
                    temporary.unlink(missing_ok=True)
        return [dest / name for name in outputs]
