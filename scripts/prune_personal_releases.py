"""Remove older releases and tags created by Personal Release."""

import json
import os
import re
import subprocess

pages = json.loads(subprocess.check_output([
    'gh', 'api', '--paginate', '--slurp', 'repos/{owner}/{repo}/releases?per_page=100',
]))
releases = [
    release for page in pages for release in page
    if not release['draft'] and not release['prerelease']
    and re.fullmatch(r'personal-\d+\.\d+\.\d+\.\d+-[0-9a-f]{7}', release['tag_name'])
]
releases.sort(key=lambda r: (r['published_at'], r['id']), reverse=True)

# Skip cleanup if the API hasn't caught up with the release just published.
if os.environ['TAG'] not in {r['tag_name'] for r in releases[:5]}:
    print('::warning::Current release missing from the latest five. Skipping cleanup.')
    raise SystemExit(0)

for release in releases[5:]:
    subprocess.run(['gh', 'release', 'delete', release['tag_name'], '--cleanup-tag', '--yes'], check=True)
