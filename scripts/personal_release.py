"""Build the personal Jellyfin package and its single-version repository manifest."""

import hashlib
import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

project = Path('Jellyfin.Plugin.AiSearch')
meta = json.loads((project / 'meta.json').read_text(encoding='utf-8'))
upstream = meta['version']
# Jellyfin uses a numeric four-part version for updates and client cache busting.
revision = 10000 + int(os.environ['GITHUB_RUN_NUMBER'])
version = f"{upstream.rsplit('.', 1)[0]}.{revision}"
sha = os.environ['GITHUB_SHA'][:7]
tag = f'personal-{version}-{sha}'
repo = os.environ['GITHUB_REPOSITORY']
timestamp = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

dist = Path('dist')
dist.mkdir(exist_ok=True)
subprocess.run([
    'dotnet', 'build', str(project), '-c', 'Release', '-o', str(dist / 'build'),
    f'-p:Version={version}', f'-p:AssemblyVersion={version}', f'-p:FileVersion={version}',
], check=True)

cover = project / 'ai-search.png'
meta.update(version=version, timestamp=timestamp, owner=repo.split('/')[0], imagePath=cover.name)
package = dist / f'ai-search_{version}.zip'
with ZipFile(package, 'w', ZIP_DEFLATED) as archive:
    dll = dist / 'build' / f'{project.name}.dll'
    archive.write(dll, dll.name)
    archive.write(cover, cover.name)
    archive.writestr('meta.json', json.dumps(meta, indent=4))

plugin = {key: meta[key] for key in ('guid', 'name', 'description', 'overview', 'owner', 'category')}
release_url = f'https://github.com/{repo}/releases/download/{tag}'
plugin['imageUrl'] = f'{release_url}/{cover.name}'
plugin['versions'] = [{
    'version': version,
    'changelog': f'Personal build {sha} based on upstream {upstream}.',
    'targetAbi': meta['targetAbi'],
    'sourceUrl': f'{release_url}/{package.name}',
    'checksum': hashlib.md5(package.read_bytes()).hexdigest(),
    'timestamp': timestamp,
}]
(dist / 'manifest.json').write_text(json.dumps([plugin], indent=4), encoding='utf-8')

with open(os.environ['GITHUB_ENV'], 'a', encoding='utf-8') as env:
    print(f'TAG={tag}\nVERSION={version}\nUPSTREAM_VERSION={upstream}', file=env)
