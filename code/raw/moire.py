#!/usr/bin/env python3
# © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
"""moire.py — la parité d'axes comme moiré : ce qui est exact, ce qui ne l'est pas.

(i)  parité (XOR sur {0,1}) = produit de signes (±1) : identité, vérifiée.
(ii) superposition de deux transparents = ET (produit sur {0,1}) ≠ XOR : écart compté.
(iii) deux réseaux de bandes polarisantes (0°/90°) transmettent là où les
      polarisations sont parallèles : XNOR = complément du XOR — réalisation exacte.
(iv) harmoniques : le doublement e ↦ 2e envoie le niveau θ de φ sur le niveau 2θ,
     i.e. φ(x) ↦ φ(2x) sur la porteuse ; mais une onde carrée n'a que des harmoniques
     impairs, donc ce n'est PAS une relation d'harmonique entre figures de parité.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import codes_cles as cc
pts = pts_C1()
T0 = ['T0 YANG', 'T0 YANG MUT', 'T0 YIN', 'T0 YIN MUT']
fig = {nm: np.bitwise_xor.reduce([cc.key_vec(k, pts) for k in cc.FAMK[nm]]) for nm in T0}
# (i) XOR = produit de signes
ok = True
for a in T0:
    for b in T0:
        s = (1 - 2*fig[a].astype(int)) * (1 - 2*fig[b].astype(int))   # ±1
        ok &= np.array_equal((1 - s)//2, fig[a] ^ fig[b])
print('(i)  XOR = produit de signes sur les 16 paires T0 :', ok)
# (ii) ET contre XOR sur les 6 paires distinctes
for i, a in enumerate(T0):
    for b in T0[i+1:]:
        et = fig[a] & fig[b]; x = fig[a] ^ fig[b]
        print(f'(ii) {a} , {b} : cases où ET ≠ XOR = {int((et != x).sum())}/144  (ET = {int(et.sum())} sombres, XOR = {int(x.sum())})')
# (iii) polariseurs : transmission ssi même orientation = XNOR
a, b = fig['T0 YIN'], fig['T0 YANG']
print('(iii) XNOR (polariseurs) = complément du XOR :', np.array_equal(1 - (a ^ b), (a == b).astype(np.uint8)))
# (iv) harmoniques d'une onde carrée : seuls les impairs
x = np.arange(0, 12, 1/64); sq = np.sign(np.cos(np.pi*x/3)); sq[sq == 0] = 1
F = np.abs(np.fft.rfft(sq)) / len(sq); fund = 2  # 2 périodes sur 12
print('(iv) amplitudes relatives des harmoniques 1..6 de l\'onde carrée :', [round(F[fund*h]/F[fund], 3) for h in range(1, 7)])
c = np.cos(np.pi*x/3); F2 = np.abs(np.fft.rfft(c*np.cos(np.pi*x/3*2)))/len(x)
print('(iv) porteuse : φ(x)·φ(2x) contient les fréquences 1 et 3 (somme/différence) :', [round(F2[fund*h]/max(F2), 2) for h in range(0, 5)])
