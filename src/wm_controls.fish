# The GTK PNGs are 14 px at 1x. These six SVGs have a 16 px page.
# close_unfocused@2.png uses the original GTK 1x raster at 2x.
set -l path (dirname (status filename))/../assets
for item in close close_prelight min min_prelight maximize maximize_prelight
    inkscape "$path/$item.svg" --export-width=28 --export-filename="$path/$item@2.png"; or exit 1
    if command -q optipng
        optipng -o2 --quiet "$path/$item@2.png"; or exit 1
    end
end
