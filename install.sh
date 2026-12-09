#!/usr/bin/env bash
set -euo pipefail

name=Sweet-Portable
marker=.sweet-portable-owner
identity='Sweet Portable EliverLara Ambar Blue'
source_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
themes=${HOME:?HOME is required}/.themes
target=$themes/$name

fail() { printf '%s\n' "$*" >&2; exit 1; }
case "${1:-install}" in
    install|uninstall) action=${1:-install} ;;
    *) fail "Usage: $0 [install|uninstall]" ;;
esac
[[ $# -le 1 ]] || fail "Usage: $0 [install|uninstall]"
[[ $HOME == /* && $HOME != / ]] || fail 'HOME must be an absolute user directory'
[[ ! -L $themes ]] || fail "Refusing symbolic link: $themes"
if [[ $action == uninstall && ! -e $themes ]]; then
    exit 0
fi
mkdir -p -- "$themes"
exec {lock}<"$themes"
flock -x "$lock"

owned() {
    [[ ! -L $target && -d $target && -f $target/$marker && ! -L $target/$marker ]] &&
        [[ $(<"$target/$marker") == "$identity" ]]
}
if [[ -e $target || -L $target ]]; then
    owned || fail "Refusing to modify an unmanaged theme: $target"
fi

staging=
backup=
cleanup() {
    if [[ -n $backup && ! -e $target && ! -L $target && -d $backup/$name ]]; then
        mv -nT -- "$backup/$name" "$target"
    fi
    if [[ -n $staging ]]; then
        rm -rf -- "$staging"
    fi
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

if [[ $action == install ]]; then
    staging=$(mktemp -d -- "$themes/.sweet-portable-stage.XXXXXXXX")
    cp -a -- "$source_dir"/{assets,cinnamon,gnome-shell,gtk-2.0,gtk-3.0,gtk-4.0,metacity-1,xfwm4,index.theme,LICENSE,README.md} "$staging/"
    printf '%s\n' "$identity" >"$staging/$marker"
fi

if owned; then
    backup=$(mktemp -d -- "$themes/.sweet-portable-backup.XXXXXXXX")
    mv -T -- "$target" "$backup/$name"
fi

if [[ $action == install ]]; then
    mv -nT -- "$staging" "$target"
    [[ ! -e $staging ]] || fail "Destination appeared during installation: $target"
    staging=
    printf 'Installed %s\n' "$target"
else
    printf 'Uninstalled %s\n' "$target"
fi
if [[ -n $backup ]]; then
    printf 'Backup: %s\n' "$backup/$name"
    backup=
fi
