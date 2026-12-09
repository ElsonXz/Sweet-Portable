import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
from urllib.parse import unquote, urlsplit

from test_portable import ROOT

NAMES = ('gtk.css', 'gtk-dark.css')


class Gtk4ConfigTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix='sweet-gtk4-')
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.home = self.root / 'home [é] #% "'
        self.home.mkdir()
        self.xdg = self.root / 'other config # %'
        self.config = self.xdg / 'gtk-4.0'
        self.config.mkdir(parents=True)
        self.theme = self.home / '.themes/Sweet-Portable'
        self.state = self.theme.parent / '.sweet-portable-gtk4'
        self.env = dict(os.environ, HOME=str(self.home), XDG_CONFIG_HOME=str(self.xdg),
                        XDG_CACHE_HOME=str(self.root / 'cache'))

    def installer(self, *args, expect_success=True):
        result = subprocess.run([ROOT / 'install.sh', *args], env=self.env,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, expect_success, result.stdout + result.stderr)
        return result

    def test_opt_in_resources_and_restore_after_reinstall(self):
        previous = self.config / 'gtk.css'
        previous.write_bytes(b'/* previous user CSS */\n')
        previous.chmod(0o640)
        nitrox = self.theme.parent / 'Sweet-Ambar-Blue-NitroX'
        nitrox.mkdir(parents=True)
        dark = nitrox / 'gtk-dark.css'
        dark.write_text('/* NitroX */')
        link_value = os.path.relpath(dark, self.config)
        (self.config / 'gtk-dark.css').symlink_to(link_value)
        settings = self.config / 'settings.ini'
        settings.write_text('[Settings]\n')

        self.installer('install')
        self.assertEqual(previous.read_bytes(), b'/* previous user CSS */\n')
        self.assertFalse(self.state.exists())
        self.installer('install', '--gtk4')

        for name in NAMES:
            wrapper = self.config / name
            self.assertFalse(wrapper.is_symlink())
            uri, = re.findall(r'@import url\("([^"]+)"\);', wrapper.read_text())
            self.assertIn('%23', uri)
            self.assertIn('%22', uri)
            loc = urlsplit(uri)
            self.assertEqual((loc.scheme, loc.netloc, loc.query, loc.fragment), ('file', '', '', ''))
            source = Path(unquote(loc.path))
            self.assertEqual(source, self.theme / 'gtk-4.0' / name)
            self.assertEqual(source.read_bytes(), (ROOT / 'gtk-4.0' / name).read_bytes())
            assets = set(re.findall(r'url\("\.\./assets/([^"]+)"\)', source.read_text()))
            self.assertTrue({'close.png', 'min.png', 'maximize.png', 'close@2.png'} <= assets)
            for asset in assets:
                self.assertTrue((source.parent / '../assets' / asset).is_file(), asset)
        self.assertFalse((self.xdg / 'assets').exists())

        self.installer('install', '--gtk4')
        self.installer('install')
        self.env['XDG_CONFIG_HOME'] = str(self.root / 'unused')
        self.installer('uninstall')
        self.assertEqual(previous.read_bytes(), b'/* previous user CSS */\n')
        self.assertEqual(previous.stat().st_mode & 0o777, 0o640)
        self.assertEqual(os.readlink(self.config / 'gtk-dark.css'), link_value)
        self.assertEqual(dark.read_text(), '/* NitroX */')
        self.assertEqual(settings.read_text(), '[Settings]\n')
        self.assertFalse(self.theme.exists())
        self.assertFalse(self.state.exists())

    def test_absent_files_and_protection_of_user_edits(self):
        self.env['XDG_CONFIG_HOME'] = 'relative-ignored'
        config = self.home / '.config/gtk-4.0'
        self.installer('install', '--gtk4')
        path = config / 'gtk.css'
        generated = path.read_bytes()
        path.write_text('/* local edit */')
        self.installer('install', '--gtk4', expect_success=False)
        self.installer('uninstall', expect_success=False)
        self.assertEqual(path.read_text(), '/* local edit */')
        self.assertTrue(self.theme.is_dir())
        self.assertTrue(self.state.is_dir())
        path.write_bytes(generated)
        self.installer('uninstall')
        self.assertFalse(path.exists())
        self.assertFalse((config / 'gtk-dark.css').exists())

    def test_conflicting_destination_keeps_existing_installation(self):
        self.installer('install')
        sentinel = self.theme / 'previous'
        sentinel.touch()
        (self.config / 'gtk-dark.css').mkdir()
        self.installer('install', '--gtk4', expect_success=False)
        self.assertTrue(sentinel.is_file())
        self.assertFalse((self.config / 'gtk.css').exists())
        self.assertFalse(self.state.exists())

    @unittest.skipUnless(shutil.which('gjs'), 'GJS is unavailable')
    def test_gtk_parser_uses_imported_files_directory(self):
        # A linked stylesheet with the same contents has a different GTK parser base.
        theme = self.home / 'test theme'
        local_css = theme / 'gtk-4.0/gtk.css'
        local_css.parent.mkdir(parents=True)
        assets = theme / 'assets'
        assets.mkdir()
        shutil.copyfile(ROOT / 'assets/close.png', assets / 'close.png')
        local_css.write_text('.test { background-image: url("../assets/close.png"); }\n')
        link = self.config / 'link.css'
        link.symlink_to(local_css)
        imported = self.config / 'import.css'
        imported.write_text(f'@import url("{local_css.as_uri()}");\n')
        script = self.root / 'probe.js'
        script.write_text("""
imports.gi.versions.Gtk = '4.0';
const {Gtk} = imports.gi;
for (const filename of ARGV) {
    const provider = new Gtk.CssProvider();
    provider.load_from_path(filename);
    print(provider.to_string().replaceAll('\\n', ' '));
}
""")
        result = subprocess.run(['gjs', script, local_css, link, imported],
                                env=self.env, capture_output=True, text=True)
        if 'Typelib file for namespace' in result.stderr:
            self.skipTest('GTK4 introspection is unavailable')
        self.assertEqual(result.returncode, 0, result.stderr)
        direct, linked, via_import = result.stdout.splitlines()
        self.assertIn('.test', direct)
        self.assertEqual(direct, via_import)
        self.assertNotEqual(direct, linked)
