import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

from test_portable import ROOT, png_size

GTK4 = ROOT / 'gtk-4.0'
STYLES = ('gtk.css', 'gtk-dark.css')
CONTROLS = {'close': 'close', 'maximize': 'maximize', 'minimize': 'min'}
ICON_SELECTORS = {f'windowcontrols > button.{name} > image' for name in CONTROLS}


class Gtk4WindowControlsTests(unittest.TestCase):
    def test_only_native_control_images_are_hidden(self):
        for relative in (*STYLES, 'widgets/_windows.scss'):
            with self.subTest(stylesheet=relative):
                css = (GTK4 / relative).read_text()
                self.assertNotIn('main-header-bar', css)
                css = re.sub(r'^\s*//[^\n]*', '', css, flags=re.M)
                rules = re.findall(r'([^{}]+)\{\s*opacity:\s*0\s*;\s*\}', css)
                selectors = [set(rule.strip().split(',\n')) for rule in rules
                             if 'windowcontrols' in rule]
                self.assertEqual(selectors, [ICON_SELECTORS])

    def test_existing_state_art_and_hidpi_pairs(self):
        for name in STYLES:
            css = (GTK4 / name).read_text()
            states = {'windowcontrols button:backdrop': 'close_unfocused'}
            for action, icon in CONTROLS.items():
                selector = f'windowcontrols button.{action}'
                states[selector] = icon
                states[f'{selector}:hover, {selector}:active'] = f'{icon}_prelight'
            for selector, icon in states.items():
                with self.subTest(variant=name, selector=selector):
                    rule = re.search(rf'^[ \t]*{re.escape(selector)}\s*\{{([^}}]+)\}}', css, re.M)
                    self.assertIsNotNone(rule)
                    self.assertIn('background-image: -gtk-scaled', rule[1])
                    for suffix, size in (('', 14), ('@2', 28)):
                        resource = f'{icon}{suffix}.png'
                        self.assertIn(f'url("../assets/{resource}")', rule[1])
                        self.assertEqual(png_size(ROOT / 'assets' / resource), (size, size))

    @unittest.skipUnless(shutil.which('gjs'), 'GJS is unavailable')
    def test_gtk_parser_loads_both_complete_stylesheets(self):
        with tempfile.TemporaryDirectory(prefix='sweet-gtk4-controls-') as temp:
            script = Path(temp) / 'probe.js'
            script.write_text("""
imports.gi.versions.Gtk = '4.0';
const {Gtk} = imports.gi;
for (const filename of ARGV) {
    const provider = new Gtk.CssProvider();
    const errors = [];
    provider.connect('parsing-error', (_, section, error) => errors.push(error.message));
    provider.load_from_path(filename);
    if (errors.length) {
        printerr(errors.join('\\n'));
        imports.system.exit(1);
    }
    const css = provider.to_string();
    for (const control of ['close', 'maximize', 'minimize']) {
        const rule = `windowcontrols > button.${control} > image`;
        if (!css.includes(rule)) {
            printerr(`Missing parsed selector: ${rule}`);
            imports.system.exit(1);
        }
    }
}
""")
            result = subprocess.run(
                ['gjs', script, *(GTK4 / name for name in STYLES)],
                env=dict(os.environ, XDG_CONFIG_HOME=temp, XDG_CACHE_HOME=temp),
                capture_output=True, text=True,
            )
            if 'Typelib file for namespace' in result.stderr:
                self.skipTest('GTK4 introspection is unavailable')
            self.assertEqual(result.returncode, 0, result.stderr)
