# Sweet Portable

[![Version v0.1.0-beta](https://img.shields.io/badge/version-v0.1.0--beta-blue)](CHANGELOG.md)
[![GPL version 3](https://img.shields.io/badge/license-GPL%20v3-blue)](LICENSE)
![Downloads badge placeholder](https://img.shields.io/badge/downloads-pending-lightgrey)

The downloads badge is a placeholder until the public repository and release exist.

## English

Sweet Portable is a user-local Linux desktop theme based on EliverLara's Sweet,
branch Ambar-Blue-Dark, revision `0ce3d72`.

### Install and uninstall

Extract `Sweet-Portable-v0.1.0-beta.tar.gz` with a tool that preserves symbolic
links. The installer requires Bash, GNU coreutils and `flock` from util-linux.
Run these commands from the extracted directory:

```sh
./install.sh install
# To uninstall later:
./install.sh uninstall
```

Select **Sweet-Portable** in your desktop's appearance settings after installation.
The theme is installed in `~/.themes/Sweet-Portable` without elevated privileges.
GNOME Shell theme selection depends on the User Themes extension. Candy Icons
is an optional icon theme referenced by the original configuration.

Reinstallation and uninstallation move the previous managed copy to
`~/.themes/.sweet-portable-backup.XXXXXXXX/Sweet-Portable` and print its path.
To restore a backup, uninstall the active copy and move the chosen backup's
`Sweet-Portable` directory back under `~/.themes/`. The installer refuses a
destination owned by another theme or a destination that is a symbolic link.

### Validation and limitations

On Ubuntu 26.04.1 LTS with GNOME 50.1 and Wayland, GTK3 and GNOME Shell worked in
manual testing and GTK4 passed an initial check. User-local installation
completed and the existing customized theme was preserved. The session stayed
at 1×, so visual HiDPI rendering remains unverified. Full Libadwaita compatibility
and other desktop and toolkit versions remain unverified.

For changes and source-tree tests, see the [changelog](CHANGELOG.md) and the
[maintenance section](#source-maintenance--manutenção-do-código-fonte).

## Português

Sweet Portable é um tema Linux instalável no diretório do usuário, baseado no
Sweet de EliverLara, branch Ambar-Blue-Dark, revisão `0ce3d72`.

### Instalação e desinstalação

Extraia `Sweet-Portable-v0.1.0-beta.tar.gz` com uma ferramenta que preserve os
links simbólicos. O instalador requer Bash, GNU coreutils e `flock`, do pacote
util-linux. Execute os comandos a partir da pasta extraída:

```sh
./install.sh install
# Para desinstalar depois:
./install.sh uninstall
```

Selecione **Sweet-Portable** na ferramenta de aparência após a instalação. O
tema fica em `~/.themes/Sweet-Portable` e dispensa privilégios administrativos.
A seleção do tema do GNOME Shell depende da extensão User Themes. Candy Icons
é um tema de ícones opcional referenciado pela configuração original.

Ao reinstalar ou desinstalar, o instalador move a cópia gerenciada anterior para
`~/.themes/.sweet-portable-backup.XXXXXXXX/Sweet-Portable` e mostra o caminho.
Para restaurar, desinstale a cópia ativa e mova a pasta `Sweet-Portable` do backup
escolhido de volta para `~/.themes/`. O instalador recusa destinos pertencentes a
outros temas e destinos que sejam links simbólicos.

### Validação e limitações

Nos testes manuais em Ubuntu 26.04.1 LTS, com GNOME 50.1 e Wayland, GTK3 e GNOME
Shell funcionaram e GTK4 passou na verificação inicial. A instalação no
diretório do usuário foi concluída e o tema personalizado existente foi
preservado. Como a sessão permaneceu em 1×, a renderização visual em HiDPI ainda
precisa ser confirmada. A compatibilidade completa com Libadwaita e com outras
versões dos ambientes e toolkits também segue sem validação.

Consulte o [histórico de alterações](CHANGELOG.md).

## Source maintenance / Manutenção do código-fonte

Run the five automated tests from a source checkout with Python 3.9 or later.
Execute os cinco testes automatizados a partir do código-fonte com Python 3.9
ou mais recente.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

To regenerate the reference asset with Inkscape 1.x, run the commands below.
Para reexportar o recurso de referência com Inkscape 1.x, use os comandos abaixo.
OptiPNG é opcional / OptiPNG is optional.

```sh
python3 src/render-gtk3-assets.py gtk3-assets-dark checkbox-checked-dark
python3 src/render-gtk3-assets-hidpi.py gtk3-assets-dark checkbox-checked-dark
```

## Credits and license / Créditos e licença

Original theme and artwork by EliverLara and the Sweet contributors, including
the original GNOME community credit in the Metacity export scripts. [Upstream Sweet](https://github.com/EliverLara/Sweet)

Tema original e arte de EliverLara e dos colaboradores do Sweet, com o crédito
original à comunidade GNOME nos scripts de exportação do Metacity. [Projeto Sweet original](https://github.com/EliverLara/Sweet)

The original GPL version 3 license text is preserved. O texto original da
licença GPL versão 3 foi preservado. [LICENSE](LICENSE)
