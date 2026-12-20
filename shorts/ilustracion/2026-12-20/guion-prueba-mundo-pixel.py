"""Prueba del director de arte (20 dic): mundo_pixel() en un Short retro"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")); os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
motor.RETRO["on"] = True
SEG = [("A", "Este juego hace algo raro si no tocas el control.", "Este juego hace algo raro si no tocas el control."), ("B", "Espera un minuto, y el héroe se duerme.", "Espera un minuto, y el héroe se duerme."), ("C", "Pero si regresas al castillo, todo cambia.", "Pero si regresas al castillo, todo cambia.")]
preparar(SEG); GANCHO["texto"] = "NO TOQUES NADA"; GANCHO["resalta"] = ["NADA"]; GANCHO["y"] = 420
def esc_A(F, t, lt, e): mundo_pixel(F, t, lt, "dia", "plomero", enemigo="caracol", x0=8, hud=None)
def esc_B(F, t, lt, e): mundo_pixel(F, t, lt, "desierto", "explorador", "quieto", enemigo=None, hud="TIEMPO", valor=f"{int(60 - lt * 12):03d}", monedas=False, hoyos=False, plataformas=False, extras=[("reloj", 56, 2)], pixel=15 if lt < 1.3 else 20); chip(F, 540, 450, "60 SEGUNDOS")
def esc_C(F, t, lt, e): mundo_pixel(F, t, lt, "castillo", "caballero", enemigo="fantasma", x0=4) if lt < 1.5 else (mundo_pixel(F, t, lt - 1.5, "castillo", None, "quieto", enemigo=None, hud=None, monedas=False, hoyos=False, plataformas=False), persona(F, "caballero", 560, 1330, tam=560, t=t, lt=lt - 1.5, gesto="festeja"))
ESCENAS = {k: globals()["esc_" + k] for k in "ABC"}
if __name__ == "__main__": producir(ESCENAS)
