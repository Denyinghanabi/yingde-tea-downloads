"""Build the active download site with one unchanged ZIP archive."""
import argparse
import hashlib
from pathlib import Path
import shutil
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
ARCHIVE = SITE / 'downloads/1.zip'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=ARCHIVE)
    source = parser.parse_args().source.resolve()
    if not source.is_file():
        parser.error('The ZIP source does not exist.')
    if source.stat().st_size > 25 * 1024 * 1024:
        parser.error('The ZIP exceeds the static asset size limit of 25 MiB.')
    with zipfile.ZipFile(source) as archive:
        if archive.testzip() is not None:
            parser.error('The ZIP integrity check failed.')
    ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
    if source != ARCHIVE.resolve():
        shutil.copyfile(source, ARCHIVE)
    data = ARCHIVE.read_bytes()
    checksum = hashlib.sha256(data).hexdigest()
    size = f'{len(data) / 1024 / 1024:.1f} MB'
    template = (ROOT / 'scripts/index.template.html').read_text(encoding='utf-8')
    html = template.replace('{{SIZE}}', size).replace('{{VERSION}}', checksum[:12])
    (SITE / 'index.html').write_text(html, encoding='utf-8', newline='\n')
    print(f'Published download 1: {len(data)} bytes; SHA-256 {checksum}')


if __name__ == '__main__':
    main()
