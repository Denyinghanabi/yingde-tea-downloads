"""Prepare the three unchanged module archives and their download manifest."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
RELEASE = ROOT / 'output/release'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sources', type=Path, default=ROOT / 'scripts/delivery_sources.json')
    config = json.loads(parser.parse_args().sources.read_text(encoding='utf-8-sig'))
    selected = config['files']
    if [item['name'] for item in selected] != ['1.zip', '2.zip', '3.zip']:
        parser.error('Exactly 1.zip, 2.zip and 3.zip are required.')
    validated = []
    for item in selected:
        source = Path(item['source']).resolve()
        if not source.is_file():
            parser.error(f'Source does not exist: {source}')
        with zipfile.ZipFile(source) as archive:
            if archive.testzip() is not None:
                parser.error(f'ZIP integrity check failed: {source}')
        if item['storage'] == 'static' and source.stat().st_size > 25 * 1024 * 1024:
            parser.error(f'Static archive exceeds 25 MiB: {source}')
        if item['storage'] not in ('static', 'release'):
            parser.error('Unknown archive storage.')
        validated.append((item, source))
    manifest = []
    for item, source in validated:
        destination = (SITE / 'downloads' if item['storage'] == 'static' else RELEASE) / item['name']
        destination.parent.mkdir(parents=True, exist_ok=True)
        if source != destination.resolve():
            shutil.copyfile(source, destination)
        with destination.open('rb') as stream:
            checksum = hashlib.file_digest(stream, 'sha256').hexdigest()
        manifest.append({'name': item['name'], 'module': item['module'], 'bytes': destination.stat().st_size,
                         'sha256': checksum, 'storage': item['storage']})
        print(f'Prepared {item["name"]}: {destination.stat().st_size} bytes; SHA-256 {checksum}', flush=True)
    (SITE / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    release_base = f'https://github.com/Denyinghanabi/yingde-tea-downloads/releases/download/{config["release_tag"]}/'
    routes = {f'/downloads/{item["name"]}': {'asset': item['name'], 'bytes': item['bytes'], 'sha256': item['sha256']}
              for item in manifest if item['storage'] == 'release'}
    (ROOT / 'download-files.js').write_text('export const RELEASE = ' + json.dumps(release_base) + ';\n'
                                           + 'export const FILES = ' + json.dumps(routes, indent=2) + ';\n', encoding='utf-8')


if __name__ == '__main__':
    main()
