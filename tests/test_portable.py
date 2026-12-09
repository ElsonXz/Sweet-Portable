import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from render_assets import baseplates, png_size

UNPAIRED = {
    'radio-selected', 'radio-selected-insensitive', 'radio-unselected',
    'radio-unselected-hover', 'radio-unselected-insensitive',
    'scale-slider', 'scale-slider-hover',
}
SWITCHES = {
    'switch-slider-insensitive', 'switch-slider-off',
    'switch-slider-on', 'switch-slider-on-insensitive',
}


def visible_paths(root, pattern):
    return (path for path in root.rglob(pattern)
            if not any(part.startswith('.') for part in path.relative_to(root).parts))


class PortableTests(unittest.TestCase):
    def test_png_dimensions(self):
        orphans = set()
        for png in visible_paths(ROOT, '*.png'):
            with self.subTest(png=png.relative_to(ROOT)):
                width, height = png_size(png)
                self.assertGreater(min(width, height), 0)
                if not png.stem.endswith('@2'):
                    continue
                name = png.stem[:-2]
                one = png.with_stem(name)
                if one.is_file():
                    self.assertEqual((width, height), tuple(2 * n for n in png_size(one)))
                else:
                    self.assertEqual(png.parent, ROOT / 'assets')
                    orphans.add(name)
                    if name in SWITCHES:
                        self.assertTrue(one.with_suffix('.svg').is_file())
        self.assertEqual(orphans, UNPAIRED | SWITCHES)

    def test_checkbox_baseplate(self):
        matrix = ROOT / 'src/gtk3/gtk3-assets-dark.svg'
        checkbox = ROOT / 'assets/checkbox-checked-dark.png'
        self.assertEqual(dict(baseplates(matrix))[checkbox], 'rect16x16')
        self.assertEqual(png_size(checkbox), (16, 16))
        self.assertEqual(png_size(checkbox.with_stem(checkbox.stem + '@2')), (32, 32))

    def check_css(self, root):
        for css in visible_paths(root, '*.css'):
            content = re.sub(r'/\*.*?\*/', '', css.read_text(), flags=re.S)
            self.assertNotIn('resource:///org/gnome/shell/theme/noise-texture.png', content)
            refs = re.findall(r'''url\(\s*["']?([^"')]+)''', content)
            refs += re.findall(r'''@import\s+["']([^"']+)''', content)
            for url in refs:
                if re.match(r'^[a-z][a-z0-9+.-]*:|^#', url, re.I):
                    continue
                target = css.parent / url.strip().split('#', 1)[0]
                self.assertTrue(target.is_file(), f'{css}: {url}')
                self.assertTrue(target.resolve().is_relative_to(root), f'{css}: {url}')

    def check_links(self, root):
        for link in visible_paths(root, '*'):
            if link.is_symlink():
                self.assertFalse(link.readlink().is_absolute(), str(link))
                self.assertTrue(link.exists(), str(link))
                self.assertTrue(link.resolve().is_relative_to(root), str(link))

    def test_css_references(self):
        self.check_css(ROOT)

    def test_relative_symlinks(self):
        self.check_links(ROOT)

    def test_install_backup_and_uninstall(self):
        with tempfile.TemporaryDirectory(prefix='sweet-test-') as temp:
            home = Path(temp) / 'home with spaces'
            home.mkdir()
            themes = home / '.themes'
            target = themes / 'Sweet-Portable'

            def run(action, status=0):
                result = subprocess.run(
                    [ROOT / 'install.sh', action], cwd=temp,
                    env=dict(os.environ, HOME=str(home)), capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, status, result.stdout + result.stderr)

            themes.mkdir()
            other = themes / 'Sweet-Ambar-Blue-NitroX'
            other.mkdir()
            sentinel = other / 'sentinel'
            sentinel.write_text('untouched')
            target.symlink_to(other, target_is_directory=True)
            run('install', 1)
            run('uninstall', 1)
            self.assertTrue(target.is_symlink())
            target.unlink()
            target.mkdir()
            run('install', 1)
            run('uninstall', 1)
            self.assertTrue(target.is_dir())
            target.rmdir()

            run('install')
            self.assertEqual((target / 'LICENSE').read_bytes(), (ROOT / 'LICENSE').read_bytes())
            self.check_css(target)
            self.check_links(target)
            (target / 'local-change').write_text('back me up')
            run('install')
            self.assertEqual(len(list(themes.glob('.sweet-portable-backup.*/Sweet-Portable/local-change'))), 1)
            self.assertFalse((target / 'local-change').exists())
            run('uninstall')
            run('uninstall')
            self.assertFalse(target.exists())
            self.assertEqual(len(list(themes.glob('.sweet-portable-backup.*/Sweet-Portable'))), 2)
            self.assertEqual(sentinel.read_text(), 'untouched')


if __name__ == '__main__':
    unittest.main()
