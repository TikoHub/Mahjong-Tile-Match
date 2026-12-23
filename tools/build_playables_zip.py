"""Build the YouTube Playables upload: dist/mahjong-tile-match-playables.zip

Packs index.html and the assets the game actually loads. Dev files (README, .github, sounds/,
tools/) and unused art/music are left out. Checks the Playables file rules on the way.
Run from the project folder:  python tools/build_playables_zip.py
"""
import os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'dist', 'mahjong-tile-match-playables.zip')
INCLUDE = ['index.html', 'assets']
UNUSED = {  # in the repo, but the game never loads them
    'assets/flower.png', 'assets/flower_blue.png', 'assets/flower_green.png',
    'assets/pin1.png', 'assets/sou1.svg', 'assets/peacock.png', 'assets/music/song2.mp3',
    *('assets/f/ft_%s.svg' % n for n in ('plum', 'orchid', 'chrys', 'bamboo', 'spring', 'summer', 'autumn', 'winter')),
}
NAME_OK = re.compile(r'^[A-Za-z0-9_.\-]+$')
MiB = 1024 * 1024

files = []
for item in INCLUDE:
    p = os.path.join(ROOT, item)
    if os.path.isfile(p):
        files.append(item)
    else:
        for d, _, fs in os.walk(p):
            for f in fs:
                files.append(os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, '/'))
files = sorted(f for f in files if f not in UNUSED)

problems, total = [], 0
for f in files:
    size = os.path.getsize(os.path.join(ROOT, f))
    total += size
    if not all(NAME_OK.match(part) for part in f.split('/')):
        problems.append('bad file name: ' + f)
    if size >= 30 * MiB:
        problems.append('file over 30 MiB: ' + f)
    elif size > 512 * 1024:
        print('note: over the 512 KiB "should" size: %s (%.2f MiB)' % (f, size / MiB))
if len(files) > 8000:
    problems.append('more than 8000 files')
if total >= 30 * MiB:
    problems.append('bundle over 30 MiB')
if problems:
    sys.exit('\n'.join(problems))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in files:
        z.write(os.path.join(ROOT, f), f)
print('%d files, %.2f MiB unpacked, zip %.2f MiB -> %s' % (len(files), total / MiB, os.path.getsize(OUT) / MiB, OUT))
