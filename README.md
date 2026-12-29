# Sweet Portable

[![Version v0.1.3-beta](https://img.shields.io/badge/version-v0.1.3--beta-blue)](CHANGELOG.md)
[![GPL version 3](https://img.shields.io/badge/license-GPL%20v3-blue)](LICENSE)
[![Downloads](https://img.shields.io/github/downloads/ElsonXz/Sweet-Portable/total?color=blue)](https://github.com/ElsonXz/Sweet-Portable/releases)

## English

Sweet Portable is a user-local Linux desktop theme based on EliverLara's Sweet,
branch Ambar-Blue-Dark, revision `0ce3d72`.

### Install and uninstall

Extract `Sweet-Portable-v0.1.3-beta.tar.gz` with a tool that preserves symbolic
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

### Google Chrome and Firefox on Flatpak

With Sweet Portable installed, grant each browser read-only access to the theme
and select it through `GTK_THEME`. Fully quit and reopen each browser after
changing its overrides.

```bash
flatpak override --user \
    --filesystem="$HOME/.themes/Sweet-Portable:ro" \
    --env=GTK_THEME=Sweet-Portable \
    com.google.Chrome

flatpak override --user \
    --filesystem="$HOME/.themes/Sweet-Portable:ro" \
    --env=GTK_THEME=Sweet-Portable \
    org.mozilla.firefox
```

- **Chrome:** Open `chrome://settings/appearance` and select **GTK** or
  **Use GTK theme** under **Theme**. The two Chrome overrides survived an
  actual Chrome update during testing. [Chromium GTK theme integration](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/linux/gtk_theme_integration.md)
- **Firefox:** Open **Menu → More tools → Customize Toolbar**, enable
  **Title Bar** at the bottom, and click **Done**. [Mozilla toolbar help](https://support.mozilla.org/en-US/kb/customize-firefox-controls-buttons-and-toolbars)

To undo just these overrides, edit the file for the relevant app ID under
`${XDG_DATA_HOME:-$HOME/.local/share}/flatpak/overrides/`. In `[Context]`, remove
only the theme path's semicolon-delimited entry from `filesystems`, keeping the
other entries. The path may appear as `~/.themes/Sweet-Portable:ro` or with the
home directory expanded. If a different access mode for the same path existed
before, restore that entry. In `[Environment]`, remove only
`GTK_THEME=Sweet-Portable` or restore its previous value if it was set. If
`GTK_THEME` was previously explicitly unset, restore that entry in
`unset-environment` under `[Context]`. An app-wide `flatpak override --reset`
would also clear unrelated overrides. Restore the previous Chrome theme or
Firefox title-bar preference if desired, then restart the browser.
[Flatpak override reference](https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-override)

### VS Code (DEB)

On GNOME 50.1 with Wayland, the DEB build used the desktop window decorations
with this user setting in `settings.json`:

```json
{
    "window.titleBarStyle": "native"
}
```

Quit VS Code completely and reopen it. **Dark Modern** is an optional editor
color theme. The validated setup used the standard launcher and environment.

### Validation and limitations

The v0.1.3-beta fixes the **Open** button contrast in the Nautilus 50 file
chooser. Automated checks covered both GTK4 stylesheets. The fix was visually
approved in dark mode on NitroX.

The generalized GTK4 window-control selector was visually validated in
Terminal Zash 0.8.58 on Ubuntu 26.04.1 LTS, GNOME 50.1 and Wayland. After
installing the v0.1.2-beta archive with `--gtk4`, launching Zash normally
showed the themed controls without overlapping native icons. The test
required neither temporary CSS nor special launch commands.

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

Extraia `Sweet-Portable-v0.1.3-beta.tar.gz` com uma ferramenta que preserve os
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

### Google Chrome e Firefox no Flatpak

Com o Sweet Portable instalado, dê a cada navegador acesso somente de leitura
ao tema e selecione-o com `GTK_THEME`. Encerre completamente o navegador e
abra-o novamente depois de alterar os overrides.

```bash
flatpak override --user \
    --filesystem="$HOME/.themes/Sweet-Portable:ro" \
    --env=GTK_THEME=Sweet-Portable \
    com.google.Chrome

flatpak override --user \
    --filesystem="$HOME/.themes/Sweet-Portable:ro" \
    --env=GTK_THEME=Sweet-Portable \
    org.mozilla.firefox
```

- **Chrome.** Abra `chrome://settings/appearance` e selecione **GTK** ou
  **Usar tema GTK** em **Tema**. Os dois overrides do Chrome foram preservados
  após uma atualização real do navegador. [Integração GTK do Chromium](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/linux/gtk_theme_integration.md)
- **Firefox.** Abra **Menu → Mais ferramentas → Personalizar barra de
  ferramentas**, marque **Barra de título** na parte inferior e clique em
  **Concluído**. [Ajuda do Firefox](https://support.mozilla.org/pt-BR/kb/personalize-controles-botoes-e-barras-de-ferramentas)

Para desfazer somente esses overrides, edite o arquivo do ID do aplicativo em
`${XDG_DATA_HOME:-$HOME/.local/share}/flatpak/overrides/`. Em `[Context]`,
remova de `filesystems` apenas a entrada do caminho do tema, delimitada por
ponto e vírgula, e preserve as demais. O caminho pode aparecer como
`~/.themes/Sweet-Portable:ro` ou com o diretório pessoal expandido. Se o mesmo
caminho já tinha outro modo de acesso, restaure a entrada anterior. Em
`[Environment]`, remova somente `GTK_THEME=Sweet-Portable` ou restaure seu
valor anterior, se havia um. Se `GTK_THEME` estava explicitamente suprimida,
restaure sua entrada em `unset-environment` na seção `[Context]`. Um
`flatpak override --reset` apagaria também os outros overrides do aplicativo.
Se desejar, restaure a preferência de tema do Chrome ou de barra de título do
Firefox e reinicie o navegador. [Referência do Flatpak](https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-override)

### VS Code (DEB)

Em GNOME 50.1 com Wayland, o pacote DEB usou as decorações da janela do
ambiente com esta preferência de usuário em `settings.json`:

```json
{
    "window.titleBarStyle": "native"
}
```

Encerre completamente o VS Code e abra-o novamente. **Dark Modern** é um tema
de cores opcional do editor. O teste usou o lançador e o ambiente padrão.

### Validação e limitações

A v0.1.3-beta corrige o contraste do botão **Abrir** no seletor de arquivos
do Nautilus 50. As verificações automatizadas cobriram as duas folhas GTK4.
A correção foi aprovada visualmente no modo escuro no NitroX.

O seletor generalizado dos controles GTK4 foi validado visualmente no
Terminal Zash 0.8.58 em Ubuntu 26.04.1 LTS, GNOME 50.1 e Wayland. Após
instalar o pacote v0.1.2-beta com `--gtk4`, a abertura normal do Zash exibiu
os controles do tema sem a sobreposição dos ícones nativos. O teste dispensou
CSS temporário e comandos especiais de inicialização.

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
