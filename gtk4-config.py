#!/usr/bin/env python3
"""Manage the optional GTK4 user styles under the installer's lock."""

import os
from pathlib import Path
import shutil
import sys
import tempfile

NAMES = ('gtk.css', 'gtk-dark.css')


def present(path):
    return path.is_symlink() or path.exists()


def copy_entry(source, destination):
    if present(source):
        if not (source.is_symlink() or source.is_file()):
            raise ValueError(f'Expected a file or symbolic link: {source}')
        shutil.copy2(source, destination, follow_symlinks=False)


def replace_pair(config, source, rollback, work):
    staged = work / 'staged'
    staged.mkdir()
    for name in NAMES:
        copy_entry(source / name, staged / name)

    changed = []
    try:
        for name in NAMES:
            dest = config / name
            if present(staged / name):
                (staged / name).replace(dest)
            else:
                dest.unlink(missing_ok=True)
            changed.append(name)
    except OSError:
        for name in reversed(changed):
            copy_entry(rollback / name, staged / name)
            if present(staged / name):
                (staged / name).replace(config / name)
            else:
                (config / name).unlink(missing_ok=True)
        raise


def configure(action, theme):
    state = theme.parent / '.sweet-portable-gtk4'
    state_exists = present(state)
    base = Path(os.environ.get('XDG_CONFIG_HOME') or Path.home() / '.config')
    if not base.is_absolute():
        base = Path.home() / '.config'
    requested = base.resolve() / 'gtk-4.0'
    if state_exists:
        if state.is_symlink() or not state.is_dir():
            raise ValueError(f'Unexpected GTK4 backup location: {state}')
        record = state / 'config-path'
        if record.is_symlink() or not record.is_file():
            raise ValueError(f'Invalid GTK4 backup metadata: {record}')
        config = Path(os.fsdecode(record.read_bytes()))
        if action == 'apply' and config != requested:
            raise ValueError(f'GTK4 is already managed in {config}. Uninstall before changing the configuration directory.')
    elif action == 'remove':
        return
    else:
        config = requested

    if not config.is_absolute() or config.is_symlink() or config.resolve() != config:
        raise ValueError(f'Refusing a changed or symbolic GTK4 configuration path: {config}')
    if config == theme.parent or theme.parent in config.parents:
        raise ValueError(f'GTK4 configuration cannot be inside the themes directory: {config}')

    wrappers = {}
    for name in NAMES:
        stylesheet = theme / 'gtk-4.0' / name
        if action == 'apply' and not stylesheet.is_file():
            raise ValueError(f'Missing theme stylesheet: {stylesheet}')
        wrappers[name] = (
            '/* Managed by Sweet Portable. */\n'
            f'@import url("{stylesheet.as_uri()}");\n'
        ).encode('ascii')

    if state_exists:
        for name, generated in wrappers.items():
            path = config / name
            if path.is_symlink() or not path.is_file() or path.read_bytes() != generated:
                raise ValueError(f'GTK4 configuration changed: {path}. Backup retained at {state}')
        if action == 'apply':
            print(f'GTK4 already enabled in {config}')
            return
        with tempfile.TemporaryDirectory(prefix='.sweet-portable-', dir=config) as temp:
            work = Path(temp)
            for name in NAMES:
                copy_entry(config / name, work / name)
            replace_pair(config, state, work, work)
        shutil.rmtree(state)
        print(f'Restored GTK4 configuration in {config}')
        return

    for name in NAMES:
        path = config / name
        if present(path) and not (path.is_symlink() or path.is_file()):
            raise ValueError(f'Expected a file or symbolic link: {path}')
    config.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.sweet-portable-', dir=config) as temp:
        work = Path(temp)
        generated = work / 'generated'
        generated.mkdir()
        for name, content in wrappers.items():
            (generated / name).write_bytes(content)
        with tempfile.TemporaryDirectory(prefix='.sweet-portable-backup-', dir=theme.parent) as temp_state:
            backup = Path(temp_state) / 'gtk4'
            backup.mkdir(mode=0o700)
            for name in NAMES:
                copy_entry(config / name, backup / name)
            (backup / 'config-path').write_bytes(os.fsencode(config))
            shutil.copytree(generated, backup / 'generated')
            backup.rename(state)
        try:
            replace_pair(config, generated, state, work)
        except BaseException:
            # Keep the saved files if the replacement or its rollback failed.
            print(f'GTK4 backup retained at {state}', file=sys.stderr)
            raise
    print(f'Enabled GTK4 in {config}; previous configuration saved at {state}')


if __name__ == '__main__':
    try:
        configure(sys.argv[1], Path(sys.argv[2]).resolve())
    except (OSError, ValueError) as error:
        sys.exit(str(error))
