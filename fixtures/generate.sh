set -eu
cd /media

f='Ada Fern/Blue Harbor/01 - Dawn.mp3'
mkdir -p "$(dirname "$f")"
if [ ! -s "$f" ]; then
 ffmpeg -loglevel error -f lavfi -i sine=frequency=440:duration=12 -metadata artist="Ada Fern" -metadata album="Blue Harbor" -metadata title=Dawn -metadata track=1 -c:a libmp3lame "$f"
fi
ffprobe -v error -show_streams -show_chapters "$f" >/dev/null
f='Ada Fern/Blue Harbor/02 - Dusk.mp3'
mkdir -p "$(dirname "$f")"
if [ ! -s "$f" ]; then
 ffmpeg -loglevel error -f lavfi -i sine=frequency=540:duration=12 -metadata artist="Ada Fern" -metadata album="Blue Harbor" -metadata title=Dusk -metadata track=2 -c:a libmp3lame "$f"
fi
ffprobe -v error -show_streams -show_chapters "$f" >/dev/null
