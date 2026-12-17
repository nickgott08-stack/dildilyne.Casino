"""Kartenskin „Sigma-Lila“ (sk13): Rückseite dunkler (dunkellila Streifen, hell-lila Rand) – 17.12.2026."""
import sys
P = 'dildilyne_casino_koop.html'
s = open(P, encoding='utf-8').read()
a = 'k==="sk13"?{background:"repeating-linear-gradient(45deg,#7b2cbf 0 6px,#4a1580 6px 12px)",border:"4px solid #f0e0ff",boxShadow:"inset 0 0 12px rgba(255,59,203,.6)"}'
if a not in s:
    print('schon drin'); sys.exit()
s = s.replace(a, 'k==="sk13"?{background:"repeating-linear-gradient(45deg,#3d1670 0 6px,#1c0738 6px 12px)",border:"4px solid #d8c4ff",boxShadow:"inset 0 0 12px rgba(180,120,255,.45)"}', 1)
open(P, 'w', encoding='utf-8').write(s)
print('ok')
