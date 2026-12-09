"""The local operator's desk. Residents use the same Studio through their edition identity."""
import argparse
from contextlib import closing, contextmanager, nullcontext
import sqlite3
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import composition_music as music
import composition_writing as writing
from composition_library import HistoryLibrary
from composition_worlds import Conflict, Studio
from composition_study import StudyShelf


def media_type(name):
    return {'.mid':'audio/midi', '.svg':'image/svg+xml', '.txt':'text/plain; charset=utf-8',
            '.py':'text/plain; charset=utf-8', '.md':'text/markdown; charset=utf-8',
            '.pdf':'application/pdf', '.zip':'application/zip'}.get(Path(name).suffix.lower(), 'application/octet-stream')


def view_page(result):
    return {'items': [dict(id=r['id'], title=r['title'],
                           snippet=r.get('excerpt') or r.get('remark') or r.get('phase_title',''),
                           has_original=r.get('has_original',False),
                           excerpt_offset=r.get('excerpt_offset'),match_offset=r.get('match_offset'))
                      for r in result['items']], 'next_offset':result['next'], 'total':result['total']}


class Desk(BaseHTTPRequestHandler):
    def log_message(self, *args):
        # A query or a draft title can contain private material.
        return

    def send_bytes(self, code, data, mime='application/json; charset=utf-8', filename=None):
        self.send_response(code)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('Content-Security-Policy', "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src 'self' blob: data:; connect-src 'self'; media-src 'self' blob:; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
        if filename:
            from urllib.parse import quote
            self.send_header('Content-Disposition', "attachment; filename*=UTF-8''" + quote(filename, safe=''))
        self.end_headers()
        self.wfile.write(data)

    def send_obj(self, obj, code=200):
        self.send_bytes(code, json.dumps(obj, ensure_ascii=False).encode())

    def dispatch(self, post):
        try:
            h = self.headers.get('Host', '')
            if h not in self.server.allowed_hosts:
                return self.send_obj({'error':'Unrecognized desk address.'}, 403)
            if post and (self.headers.get('X-Composition-Request') != '1'
                         or self.headers.get_content_type() != 'application/json'
                         or self.headers.get('Origin') not in (None,'http://'+h,'https://'+h)):
                return self.send_obj({'error':'Use the local composition desk to edit.'}, 403)
            u = urlsplit(self.path)
            q = {k:v[-1] for k,v in parse_qs(u.query, max_num_fields=12).items()}
            if post:
                size = int(self.headers.get('Content-Length', '-1'))
                if not 1 <= size <= 100000:
                    return self.send_obj({'error':'Use a smaller request.'}, 413)
                obj = json.loads(self.rfile.read(size))
                if not isinstance(obj,dict):
                    raise ValueError('Expected a JSON object.')
                return self.write_route(u.path, obj)
            return self.read_route(u.path, q)
        except Conflict as exc:
            self.send_obj({'error':str(exc)},409)
        except KeyError:
            self.send_obj({'error':'Unknown record, file or required field.'},404)
        except (ValueError, TypeError, OverflowError) as exc:
            self.send_obj({'error':str(exc)},422)
        except (FileNotFoundError, OSError):
            self.send_obj({'error':'Local storage unavailable. Retry when it is ready.'},503)

    def read_route(self, path, q):
        studio, library = self.server.studio, self.server.library
        if path == '/':
            return self.send_bytes(200, Path(__file__).with_name('desk.html').read_bytes(), 'text/html; charset=utf-8')
        if path == '/api/study':
            return self.send_obj(self.server.study.list(q.get('subject')))
        if path == '/api/study/read':
            return self.send_obj(self.server.study.read(q['id'], offset=int(q.get('offset', 0)),
                                                       limit=int(q.get('limit', 3500)), name=q.get('name')))
        if path == '/api/study/file':
            shelf = self.server.study
            name, data = shelf.file(q['id'], q['name'])
            asset = next(a for a in shelf.items[q['id']]['assets'] if a['name'] == q['name'])
            return self.send_bytes(200, data, asset['media_type'], name)
        if path == '/api/catalog':
            return self.send_obj(studio.catalog())
        if path == '/api/projects':
            return self.send_obj({'projects':studio.list_projects(q.get('kind') or None)})
        if path == '/api/project':
            return self.send_obj(studio.project(q['id']))
        if path == '/api/preview':
            return self.send_bytes(200,studio.export(q['id'],'score.svg'),'image/svg+xml')
        if path == '/api/file':
            name=q['name']
            return self.send_bytes(200,studio.export(q['id'],name),media_type(name),name)
        if path == '/api/library':
            offset=int(q.get('offset',0))
            page=(library.search(q['q'],offset=offset,limit=20) if q.get('q') else
                  library.browse(route=q.get('route','chronology'),offset=offset,limit=20))
            return self.send_obj(view_page(page))
        if path == '/api/read':
            record=library.read(q['id'],offset=int(q.get('offset',0)),limit=3500)
            return self.send_obj(dict(id=record['id'],title=record['title'],text=record['text'],
                                      next_offset=record['next'],total=record['total']))
        if path == '/api/library-file':
            name,data=library.file(q['id'],original=q.get('original','0')=='1')
            return self.send_bytes(200,data,media_type(name),name)
        return self.send_obj({'error':'Unknown desk route.'},404)

    def write_route(self, path, obj):
        s=self.server.studio
        actor=self.server.actor
        if path in ('/api/create', '/api/append', '/api/finish'):
            with self.server.write_window():
                if path == '/api/create':
                    result = s.create(obj['kind'], obj['challenge_id'], obj['title'], actor, obj['request_id'])
                elif path == '/api/append':
                    result = s.append(obj['id'], actor, obj['body'], obj['expected_revision'], obj['request_id'])
                else:
                    result = s.finish(obj['id'], actor, obj['expected_revision'], obj['request_id'])
            return self.send_obj(result)
        if path == '/api/music-preview':
            challenge = obj['challenge_id']
            bodies, title = [], 'Music preview'
            if obj.get('id'):
                project = s.project(obj['id'])
                if project['kind'] != 'music' or project['challenge_id'] != challenge:
                    raise ValueError('Choose a matching music project.')
                bodies = [edit['body'] for edit in project['contributions']]
                title = project['title']
            bodies.append(music.validate_contribution(challenge, obj['body']))
            return self.send_bytes(200, music.render(title, bodies, challenge=challenge)['svg'], 'image/svg+xml')
        if path in ('/api/code-test','/api/code-run'):
            project=s.project(obj['id'])
            if project['kind'] != 'code':
                raise ValueError('Choose a coding project.')
            edits = [r['body'] for r in project['contributions']]
            if obj.get('body'):
                edits.append(obj['body'])
            if path == '/api/code-run':
                return self.send_obj({'value':writing.sandbox_run(edits,obj['name'],obj['args'])})
            outputs = writing.compose('code',project['challenge_id'],edits,title=project['title'])
            return self.send_obj({'ok':True,'files':list(outputs)})
        return self.send_obj({'error':'Unknown edit.'},404)

    def do_GET(self):
        self.dispatch(False)

    def do_POST(self):
        self.dispatch(True)


class EditionWindow:
    def __init__(self, path):
        self.path=Path(path).resolve(strict=True)
        with closing(self.connection('ro')) as conn:
            self.start,self.end = (json.loads(conn.execute('SELECT value FROM config WHERE key=?',(key,)).fetchone()[0])
                                   for key in ('start','end'))

    def connection(self, mode):
        return sqlite3.connect(self.path.as_uri()+'?mode='+mode,uri=True,timeout=10)

    def check_clock(self):
        if not self.start <= time.time() < self.end:
            raise Conflict('The edition is outside its scheduled writing hours. Finished files remain available.')

    @contextmanager
    def guard(self):
        self.check_clock()
        with closing(self.connection('rw')) as conn:
            conn.execute('BEGIN IMMEDIATE')
            closed=json.loads(conn.execute("SELECT value FROM config WHERE key='closed'").fetchone()[0])
            opened=conn.execute("SELECT 1 FROM turns WHERE id='opening' AND kind='opening'").fetchone()
            if closed or not opened:
                raise Conflict('The edition has not opened or has already closed.')
            yield


def serve(studio, library, port=7349, window=None):
    server=ThreadingHTTPServer(('127.0.0.1',port),Desk)
    server.write_window = window.guard if window else nullcontext
    server.study = StudyShelf()
    address=server.server_port
    server.studio, server.library, server.actor = studio, library, 'Commons desk operator'
    server.allowed_hosts = {f'127.0.0.1:{address}',f'localhost:{address}'}
    return server


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--store',required=True,type=Path)
    parser.add_argument('--history',required=True,type=Path)
    parser.add_argument('--port',default=7349,type=int)
    parser.add_argument('--edition-db',type=Path,help='Gate edits on a Wayfarer opening receipt and its fixed clock')
    args=parser.parse_args()
    window=EditionWindow(args.edition_db) if args.edition_db else None
    with serve(Studio(args.store,commit_check=window.check_clock if window else None),HistoryLibrary(args.history),args.port,window) as server:
        server.serve_forever()
