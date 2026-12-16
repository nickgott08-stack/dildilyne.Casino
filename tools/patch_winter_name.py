"""Winter-Pass sichtbar machen: im Winter heißt der Pass im Lobby-Menü und in der Überschrift „❄️ WINTER-PASS“."""
import sys
P = 'dildilyne_casino_koop.html'
s = open(P, encoding='utf-8').read()
if 'N.wi?"❄️ WINTER-PASS":"🎫 SIGMA-PASS"' in s:
    print('schon drin'); sys.exit()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('Stelle nicht gefunden: ' + a[:60])
    s = s.replace(a, b)
rep('"🎫 SIGMA-PASS",N.wi?"❄️ WINTER-PASS • noch "', 'N.wi?"❄️ WINTER-PASS":"🎫 SIGMA-PASS",N.wi?"noch "')
rep('it("🎫","SIGMA-PASS",13,', 'it(wiOn()?"❄️":"🎫",wiOn()?"WINTER-PASS":"SIGMA-PASS",13,')
open(P, 'w', encoding='utf-8').write(s)
print('ok')
