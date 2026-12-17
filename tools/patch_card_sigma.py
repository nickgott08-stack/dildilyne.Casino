"""Kartenskin „Sigma-Lila“ (sk13, alter Sigma-Pass): Vorderseite dunkellila mit leichtem Verlauf statt hellem Lila,
Symbole/Zahlen hell lila (17.12.2026)."""
import sys
P = 'dildilyne_casino_koop.html'
s = open(P, encoding='utf-8').read()
a = 'k==="sk13"?{background:"linear-gradient(160deg,#8a3fd1,#3c0f6e)",color:red?"#ffb3e0":"#ffffff",'
if a not in s:
    print('schon drin'); sys.exit()
s = s.replace(a, 'k==="sk13"?{background:"linear-gradient(160deg,#3d1670,#1c0738)",color:red?"#f3b8ff":"#d8c4ff",', 1)
open(P, 'w', encoding='utf-8').write(s)
print('ok')
