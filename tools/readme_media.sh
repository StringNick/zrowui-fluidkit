#!/bin/sh
# The moving pictures of README.md, in assets/readme. app/film plays the gallery by the script in its takes.blood and gives the frames to ffmpeg.
#   tools/readme_media.sh               all of them
#   tools/readme_media.sh hover themes  only these
# Lossless is hardly larger for flat surfaces and leaves no traces behind what moves.
# Needs a Mac with Metal, ffmpeg with libwebp, and Blood in PATH. They are in git, so keep them small: every full clone of the repository brings them.
set -eu
cd "$(dirname "$0")/.."

# take | width | frames a second
LIST='
banner|1120|25
hover|640|25
controls|640|25
menus|640|25
data|640|25
chat|640|25
themes|640|25
'

if [ "${1:-}" = --one ]; then
  row=$(printf '%s\n' "$LIST" | grep "^$2|") || { echo "readme_media: no picture '$2'" >&2; exit 1; }
  IFS='|' read -r name width fps <<END
$row
END
  size=$(target/film --take "$name" --size)
  w=${size%x*} h=${size#*x}
  target/film --take "$name" --fps "$fps" --scale 2 > "$3/$name.rgba"
  ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s "$((w * 2))x$((h * 2))" -r "$fps" -i "$3/$name.rgba" -vf "scale=$width:-2:flags=lanczos" \
    -c:v libwebp_anim -lossless 1 -quality 60 -compression_level 6 -loop 0 "assets/readme/$name.webp"
  rm "$3/$name.rgba"
  printf '%8d  %s\n' "$(wc -c < "assets/readme/$name.webp")" "$name"
  exit 0
fi

[ -n "${SKIP_BUILD:-}" ] || blood build app/film --release -o target/film
mkdir -p assets/readme
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT INT TERM
[ $# -gt 0 ] || set -- $(printf '%s\n' "$LIST" | cut -d '|' -f 1)
printf '%s\n' "$@" | xargs -P 2 -I NAME sh tools/readme_media.sh --one NAME "$tmp"
