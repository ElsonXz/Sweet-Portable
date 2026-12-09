# Changelog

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
