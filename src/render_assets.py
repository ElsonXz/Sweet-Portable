"""Export artwork cropped to the rectangles in the SVG Baseplate layers."""

import argparse
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
INK = '{http://www.inkscape.org/namespaces/inkscape}'
SVG = '{http://www.w3.org/2000/svg}'


def png_size(path):
    with path.open('rb') as stream:
        header = stream.read(24)
    if len(header) != 24 or header[:16] != b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR':
        raise ValueError(f'Invalid PNG: {path}')
    return struct.unpack('>II', header[16:24])


def baseplates(source):
    for layer in ET.parse(source).getroot().iter(SVG + 'g'):
        if layer.get(INK + 'groupmode') != 'layer':
            continue
        if not layer.get(INK + 'label', '').startswith('Baseplate'):
            continue
        labels = {
            node.get(INK + 'label'): ''.join(node.itertext()).strip()
            for node in layer.findall(SVG + 'text')
        }
        rect, = layer.findall(SVG + 'rect')
        yield ROOT / labels['context'] / (labels['icon-name'] + '.png'), rect.attrib['id']


def main(group, scale):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('matrix', nargs='?', help='SVG basename without extension')
    parser.add_argument('icons', nargs='*', help='Baseplate icon names')
    args = parser.parse_args()
    directory = ROOT / 'src' / group
    sources = sorted(directory.glob('*.svg'))
    if args.matrix:
        sources = [source for source in sources if source.stem == args.matrix]
    if not sources:
        parser.error('SVG matrix not found')

    matched = set()
    for source in sources:
        for one, rect in baseplates(source):
            if args.icons and one.stem not in args.icons:
                continue
            matched.add(one.stem)
            target = one.with_stem(one.stem + '@2') if scale == 2 else one
            if not args.icons and target.exists():
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=target.parent) as temp:
                rendered = Path(temp, target.name)
                subprocess.run([
                    'inkscape', str(source), f'--export-id={rect}',
                    f'--export-dpi={96 * scale}', f'--export-filename={rendered}',
                ], check=True)
                if scale == 2 and one.exists():
                    expected = tuple(2 * dimension for dimension in png_size(one))
                    if png_size(rendered) != expected:
                        parser.exit(1, f'{target}: expected {expected}, got {png_size(rendered)}\n')
                if shutil.which('optipng'):
                    subprocess.run(['optipng', '-quiet', '-o2', str(rendered)], check=True)
                rendered.replace(target)
                print(target.relative_to(ROOT))
    if set(args.icons) - matched:
        parser.error('Unknown icons: ' + ', '.join(sorted(set(args.icons) - matched)))
