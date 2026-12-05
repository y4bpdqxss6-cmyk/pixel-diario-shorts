#!/usr/bin/env bash
# Mide el ritmo visual de un Short: cuántos cambios de imagen tiene, el hueco más largo
# sin cambio y si hay movimiento en el primer segundo.
# Uso: bash shorts/medir_ritmo.sh video.mp4
# Meta (CLAUDE.md regla 7, algo nuevo cada 2-4 s): PASA si ningún hueco dura más de 5.5 s, hay al menos
# un cambio por cada 5 s de video y se mueve desde el primer segundo. Referencia: Space Invaders (128 % visto)
# tiene 21 cambios en 38 s y hueco máximo de 5 s; Tetris espacio, 5 cambios y hueco de 10.5 s.
# Nota: cuenta cambios grandes de imagen (escena nueva, objeto que entra, zoom fuerte).
# Una animación pequeña dentro de la misma escena no cuenta como "algo nuevo".
set -euo pipefail
f="$1"
dur=$(ffprobe -v 0 -show_entries format=duration -of csv=p=0 "$f")
tiempos=$(ffmpeg -hide_banner -i "$f" -vf "scale=270:-1,select='gt(scene,0.04)',showinfo" -f null - 2>&1 \
  | grep -oE "pts_time:[0-9.]+" | cut -d: -f2 || true)
mov=$(ffmpeg -hide_banner -t 1 -i "$f" -vf "scale=270:-1,select='gt(scene,0.003)',showinfo" -f null - 2>&1 \
  | grep -c pts_time || true)
echo "$tiempos" | awk -v dur="$dur" -v mov="$mov" '
BEGIN{p=0; m=0; n=0; huecos=""}
NF{ if ($1-p>0.8) { g=$1-p; if (g>5.5) huecos=huecos sprintf(" %.1f-%.1fs", p, $1); if (g>m) m=g; p=$1; n++ } }
END{
  g=dur-p; if (g>5.5) huecos=huecos sprintf(" %.1f-%.1fs", p, dur); if (g>m) m=g;
  printf "DURACION: %.1f s\nCAMBIOS: %d\nHUECO_MAX: %.1f s\n", dur, n, m;
  printf "PRIMER_SEGUNDO: %s (%d cuadros con movimiento)\n", (mov>=5?"se mueve":"QUIETO"), mov;
  printf "HUECOS_DE_MAS_DE_5_5S:%s\n", (huecos==""?" ninguno":huecos);
  printf "RESULTADO: %s\n", (m<=5.5 && n>=dur/5 && mov>=5 ? "PASA" : "NO PASA");
}'
