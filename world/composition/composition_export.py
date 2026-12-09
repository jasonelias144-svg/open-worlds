"""Package finished compositions from a Commons studio for independent checks."""
import argparse
from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

from composition_worlds import Studio


def bundle(studio, destination):
    """Write once, including only works already finished when this snapshot begins."""
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    manifest = {'format':'wayfarer-compositions/1','projects':[]}
    with TemporaryDirectory(dir=destination.parent) as temp:
        archive = Path(temp) / 'edition.zip'
        with closing(studio.connect()) as conn, ZipFile(archive,'x',ZIP_DEFLATED) as out:
            conn.execute('BEGIN')
            projects=conn.execute("SELECT * FROM projects WHERE status='finished' ORDER BY created,id")
            for project in projects:
                record={key:project[key] for key in ('id','kind','title','challenge_id','revision')}
                record['contributions']=conn.execute(
                    'SELECT COUNT(*) FROM edits WHERE project=?',(project['id'],)).fetchone()[0]
                record['files']=[]
                for name,data,sha in conn.execute(
                        'SELECT name,content,sha256 FROM files WHERE project=? ORDER BY name',(project['id'],)):
                    if name != Path(name).name or name in ('.','..') or hashlib.sha256(data).hexdigest()!=sha:
                        raise ValueError('Invalid stored export.')
                    path=f"{project['id']}/{name}"
                    out.writestr(path,data)
                    record['files'].append({'path':path,'bytes':len(data),'sha256':sha})
                manifest['projects'].append(record)
            out.writestr('manifest.json',json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
        with ZipFile(archive) as check:
            if check.testzip() is not None:
                raise ValueError('ZIP checksum failed.')
        os.link(archive,destination)
    return manifest


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--store',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    if not (args.store/'works.sqlite').is_file():
        parser.error('No composition studio at --store')
    info=bundle(Studio(args.store),args.out)
    print(f"{len(info['projects'])} completed works in {args.out}")
