# Sweet Portable

[![Version v0.1.1-beta](https://img.shields.io/badge/version-v0.1.1--beta-blue)](CHANGELOG.md)
[![GPL version 3](https://img.shields.io/badge/license-GPL%20v3-blue)](LICENSE)
![Downloads badge placeholder](https://img.shields.io/badge/downloads-pending-lightgrey)

The downloads badge is a placeholder until the public repository and release exist.

## English

Sweet Portable is a user-local Linux desktop theme based on EliverLara's Sweet,
branch Ambar-Blue-Dark, revision `0ce3d72`.

### Install and uninstall

Extract `Sweet-Portable-v0.1.1-beta.tar.gz` with a tool that preserves symbolic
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

### Optional GTK4 configuration

Use the opt-in command if you want GTK4 applications to load Sweet Portable from
your user configuration. Python 3.9 or later is required for this operation and
for restoring the previous GTK4 files during uninstall.

```sh
./install.sh install --gtk4
```

The installer writes two regular CSS files under
`${XDG_CONFIG_HOME:-$HOME/.config}/gtk-4.0/`. Each uses a percent-encoded absolute
`file:` URI to import the installed stylesheet. With a direct symbolic link to
the original stylesheet, GTK resolves `../assets/` relative to the link's
directory. That caused missing window buttons in Nautilus and coincided with
repeated `gtk_css_section_get_bytes` assertions. An absolute import gives the
parser the correct base for the relative URLs in the theme.

Previous files or symbolic links are saved under
`~/.themes/.sweet-portable-gtk4/` and restored by `./install.sh uninstall`.
Reinstalling preserves the original backup. A plain install leaves user CSS
alone, including an already enabled Sweet Portable override. The installer
refuses to overwrite or remove a managed CSS file that has since been edited
or replaced. To proceed, save any edits separately and restore the generated CSS
from the backup's `generated/` subdirectory before retrying. If a restored
legacy link points to the removed Sweet Portable installation, it will need a
valid target again. Running applications may need to be restarted.

### Validation and limitations

On Ubuntu 26.04.1 LTS with GNOME 50.1 and Wayland, the v0.1.1-beta archive
installed successfully with `--gtk4`. Both user CSS files were regular files
with absolute imports. With the temporary `~/.config/assets` link removed,
Nautilus showed the minimize, maximize and close buttons. Its log contained
only the normal Tracker3 connection message and no `Gtk-CRITICAL` errors.

The eight switch image declarations flagged by the earlier sandboxed probe
serialized without invalid images when GTK's image decoder could run, even
without a display. This confirms asset decoding, while full visual HiDPI
rendering and complete Libadwaita compatibility remain unverified.

For changes and source-tree tests, see the [changelog](CHANGELOG.md) and the
[maintenance section](#source-maintenance--manutenção-do-código-fonte).

## Português

Sweet Portable é um tema Linux instalável no diretório do usuário, baseado no
Sweet de EliverLara, branch Ambar-Blue-Dark, revisão `0ce3d72`.

### Instalação e desinstalação

Extraia `Sweet-Portable-v0.1.1-beta.tar.gz` com uma ferramenta que preserve os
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

### Configuração GTK4 opcional

Use o comando explícito abaixo se quiser que os aplicativos GTK4 carreguem o
Sweet Portable pela configuração do usuário. Essa opção e a restauração dos
arquivos anteriores durante a desinstalação requerem Python 3.9 ou mais recente.

```sh
./install.sh install --gtk4
```

O instalador grava dois arquivos CSS regulares em
`${XDG_CONFIG_HOME:-$HOME/.config}/gtk-4.0/`. Cada arquivo importa a folha
instalada por uma URI `file:` absoluta com caracteres especiais codificados.
Com um link simbólico direto para a folha original, o GTK resolve
`../assets/` a partir do diretório do link. No Nautilus, isso fez os botões
de janela desaparecerem e coincidiu com avisos repetidos de
`gtk_css_section_get_bytes`. O import absoluto dá ao parser a base correta
para os caminhos relativos do tema.

Arquivos ou links anteriores são guardados em
`~/.themes/.sweet-portable-gtk4/` e restaurados por `./install.sh uninstall`.
A reinstalação preserva o backup original. A instalação comum deixa o CSS do
usuário como está, inclusive se o Sweet Portable já tiver sido ativado. Se um
CSS gerenciado tiver sido editado ou substituído, o instalador recusa
sobrescrevê-lo ou removê-lo. Para prosseguir, guarde as edições à parte e
restaure o CSS de `generated/` no backup antes de tentar novamente. Um link
antigo restaurado que aponte para a instalação removida do Sweet Portable
voltará a precisar de um destino válido. Pode ser necessário reiniciar os
aplicativos abertos.

### Validação e limitações

Em Ubuntu 26.04.1 LTS com GNOME 50.1 e Wayland, a instalação do pacote
v0.1.1-beta com `--gtk4` foi concluída. Os dois arquivos CSS eram regulares
e continham imports absolutos. Com o link temporário `~/.config/assets` removido,
o Nautilus mostrou os botões de minimizar, maximizar e fechar. O log trouxe
somente a mensagem normal de conexão ao Tracker3, sem erros `Gtk-CRITICAL`.

As oito declarações de imagem dos switches sinalizadas no teste em sandbox
foram serializadas sem imagens inválidas quando o decodificador do GTK pôde
funcionar, mesmo sem display. Isso confirma a decodificação dos recursos.
A renderização visual completa em HiDPI e a compatibilidade integral com
Libadwaita seguem sem validação.

Consulte o [histórico de alterações](CHANGELOG.md).

## Source maintenance / Manutenção do código-fonte

Run the automated tests from a source checkout with Python 3.9 or later.
Execute os testes automatizados a partir do código-fonte com Python 3.9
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
