import sys; sys.path.insert(0,'/home/claude/noticias-bots/shorts')
import motor, soundfile as sf, numpy as np
k = motor._modelo()
lines = {
 "p1": "Y si Mario era puro teatro, Pac-Man esconde algo peor: un nivel que nadie puede terminar.",
 "p2": "Pero un nivel roto no es nada comparado con lo que pesa esta ballena de Pokémon.",
 "fin": "¿Cuál de los tres te sorprendió más? Déjalo en los comentarios.",
}
for n,t in lines.items():
    a, sr = k.create(t, voice=motor.VOZ_ID, speed=motor.VOZ_VEL, lang=motor.VOZ_LANG)
    sf.write(f"{n}.wav", a, sr); print(n, round(len(a)/sr,2))
