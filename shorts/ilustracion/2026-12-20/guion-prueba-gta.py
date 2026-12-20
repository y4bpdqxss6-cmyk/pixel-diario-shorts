"""Prueba del director de arte (20 dic): lugares y vehículos nuevos"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")); os.chdir(os.path.dirname(os.path.abspath(__file__)))
import motor
from motor import *
GANCHO["on"] = False
SEG = [("A", "Entra a la tienda.", "Entra a la tienda."), ("B", "Cruza el pantano en aerobote.", "Cruza el pantano en aerobote."), ("C", "O ve el mar desde el aire.", "O ve el mar desde el aire."), ("D", "Y entrena en el gimnasio.", "Y entrena en el gimnasio."), ("E", "Así funciona.", "Así funciona.")]
preparar(SEG)
Q = lambda o, t, g="maneja": (lambda f, x, y, s: persona(f, o, x, y, tam=s, t=t, gesto=g, prop=False))
def esc_A(F, t, lt, e): escenario(F, t, "tienda", x=120 * lt); persona(F, "ladron", 580, 1400, tam=560, t=t, lt=lt, gesto="sorpresa", k=back(lt / 0.35))
def esc_B(F, t, lt, e): escenario(F, t, "pantano", x=420 * lt, piso=1350); aerobote(F, 600, 1430, 800, t=t, quien=Q("turista", t), copiloto=Q("ladrona", t, "festeja"))
def esc_C(F, t, lt, e): escenario(F, t, "mar", x=500 * lt, piso=1500); avioneta(F, 1300 - 420 * lt, 900, 560, t=t, quien=Q("piloto", t), manta="HOLA", voltea=True); moto_agua(F, 620, 1570, 640, t=t, quien=Q("ladron", t))
def esc_D(F, t, lt, e): escenario(F, t, "gimnasio", x=60 * lt); persona(F, "civil", 600, 1400, tam=540, t=t, lt=lt, gesto="festeja")
def esc_E(F, t, lt, e): escenario(F, t, "pizarron"); animal(F, 380, 1130, "iguana", tam=440, t=t, k=back(lt / 0.35)); animal(F, 760, 1420, "pelicano", tam=520, t=t, k=back((lt - 0.2) / 0.35))
ESCENAS = {k: globals()["esc_" + k] for k in "ABCDE"}
if __name__ == "__main__": producir(ESCENAS)
