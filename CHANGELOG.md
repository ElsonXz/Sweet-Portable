# Changelog

## v0.1.3-beta

### English

- Fixed the **Open** button contrast in the Nautilus 50 file chooser. Enabled
  confirmation buttons use white text on Ambar blue. Disabled and destructive
  actions keep their existing styling.
- Automated checks covered the light and dark GTK4 stylesheets. Visual approval
  on NitroX covered dark mode. Full visual HiDPI rendering and complete
  Libadwaita compatibility remain unverified.

### Português

- Corrigido o contraste do botão **Abrir** no seletor de arquivos do Nautilus 50.
  O botão de confirmação habilitado usa texto branco sobre azul Ambar. Ações
  desabilitadas e destrutivas mantêm o estilo anterior.
- As verificações automatizadas cobriram as folhas GTK4 clara e escura.
  A aprovação visual no NitroX cobriu o modo escuro. A validação visual completa
  em HiDPI e a compatibilidade integral com Libadwaita seguem pendentes.

## v0.1.2-beta

### English

- Suppressed duplicate GTK4 window-control icons reported in Terminal Zash
  0.8.58. The rule targets the image children of the standard minimize,
  maximize/restore and close buttons. Existing state backgrounds, HiDPI
  resources and GTK actions are preserved.
- Documented the tested Chrome and Firefox Flatpak integration, targeted
  rollback and persistence across a Chrome update. Added the tested native
  title-bar setting for VS Code DEB on GNOME 50.1 and Wayland.
- The generalized selector was visually validated in Terminal Zash 0.8.58
  on Ubuntu 26.04.1 LTS, GNOME 50.1 and Wayland. Zash was launched normally
  after installing the v0.1.2-beta archive with `--gtk4`. The themed window
  controls appeared without overlapping native icons, temporary CSS or
  special launch commands.
- The GTK4 parser and all 12 automated tests passed. Full visual HiDPI
  rendering and complete Libadwaita compatibility remain unverified.

### Português

- Ocultados os ícones duplicados de controles GTK4 observados no Terminal Zash
  0.8.58. A regra seleciona as imagens filhas dos botões padrão de minimizar,
  maximizar/restaurar e fechar. Os fundos dos estados, os recursos HiDPI e as
  ações GTK foram preservados.
- Documentadas a integração testada dos Flatpaks Chrome e Firefox, a reversão
  seletiva e a persistência após uma atualização do Chrome. Incluída a opção
  testada de barra nativa no VS Code DEB em GNOME 50.1 e Wayland.
- O seletor generalizado foi validado visualmente no Terminal Zash 0.8.58
  em Ubuntu 26.04.1 LTS, GNOME 50.1 e Wayland. Após instalar o pacote
  v0.1.2-beta com `--gtk4`, o Zash foi aberto normalmente e exibiu os
  controles do tema sem sobreposição de ícones nativos, CSS temporário ou
  comandos especiais.
- O parser GTK4 e os 12 testes automatizados passaram. A renderização visual
  completa em HiDPI e a compatibilidade integral com Libadwaita seguem sem
  validação.

## v0.1.1-beta

### English

- Fixed GTK4 resource lookup when user styles are loaded from the configuration
  directory. A direct symbolic link made GTK resolve `../assets/` from the
  link's location, hiding window controls in Nautilus. The opt-in installer
  creates regular CSS files that import the installed stylesheets via absolute,
  percent-encoded file URIs.
- Preserves previous GTK4 files and symbolic links across reinstalls and restores
  them on uninstall. Files edited after activation are protected. The theme's
  relative URLs and HiDPI artwork are unchanged.
- Verified the portable archive with `--gtk4` on Ubuntu 26.04.1 LTS, GNOME 50.1
  and Wayland. Both CSS files were regular files with absolute imports. With
  the temporary assets link removed, Nautilus showed all three window controls
  and logged only its normal Tracker3 connection message.
- The eight switch image declarations flagged in the sandbox loaded without
  invalid images when the GTK image decoder could run, even without a display.
  Full visual HiDPI rendering and Libadwaita compatibility remain unverified.

### Português

- Corrigida a resolução dos recursos GTK4 na configuração do usuário. Com
  links simbólicos diretos, o GTK resolvia `../assets/` a partir do local
  dos links, ocultando os botões de janela no Nautilus. A opção explícita do
  instalador cria arquivos CSS regulares que importam as folhas instaladas
  por URIs de arquivo absolutas e codificadas.
- Arquivos e links anteriores são preservados durante reinstalações e
  restaurados na desinstalação. Edições feitas após a ativação são protegidas.
  Os caminhos relativos e a arte HiDPI do tema foram preservados.
- O pacote portátil foi validado com `--gtk4` no Ubuntu 26.04.1 LTS, GNOME 50.1
  e Wayland. Os dois arquivos CSS eram regulares e usavam imports absolutos.
  Com o link temporário de recursos removido, os três botões de janela do
  Nautilus ficaram visíveis e o log registrou apenas a conexão normal ao Tracker3.
- As oito declarações de imagem dos switches sinalizadas no sandbox carregaram
  sem imagens inválidas quando o decodificador do GTK pôde funcionar, mesmo sem
  display. A renderização visual completa em HiDPI e a compatibilidade integral
  com Libadwaita seguem sem validação.

## v0.1.0-beta

### Added

- Portable user-local installer with backups on reinstall and uninstall.
  Existing unmanaged themes and symbolic-link destinations are protected.
- Automated checks for PNG dimensions, local CSS references, relative symbolic
  links, and the installer lifecycle.
- Portable release archive with the prebuilt theme and bilingual instructions.

### Fixed

- Corrected 92 HiDPI PNG pairs. Regenerated 64 GTK assets from verified SVG
  Baseplates and resized 21 existing GTK 2× rasters to preserve their artwork.
  Corrected seven window controls using six original SVGs and one original PNG.
- Restored four selection-mode checkbox states, each at 1× and 2×.
- Resolved missing CSS asset paths and restored the GNOME Shell noise texture
  from the bundled image. Kept the 11 HiDPI variants without PNG counterparts
  after reviewing their references.
- Removed machine-specific wallpaper and SVG export paths from the source tree.

### Validation and known limitations

- Manual testing on Ubuntu 26.04.1 LTS with GNOME 50.1 and Wayland confirmed
  user-local installation, preservation of the existing customized theme,
  GTK3 and GNOME Shell functionality, and initial GTK4 functionality.
- Five automated tests passed. Visual HiDPI rendering remains unverified
  because the manual test session stayed at 1×. Full Libadwaita compatibility
  remains unverified.
