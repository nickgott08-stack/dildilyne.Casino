"""Coup-Sperre für Julian (17.12.2026, Nicks Wunsch): Cooldown praktisch unendlich (hk.t = 8e15), die 15-Min.-Kappung
in jfix gilt für ihn nicht. Riesige Restzeit (> 1e14 ms) wird als endlose 9er-Zahl angezeigt (Roulette-Banner + Coup-Fenster)."""
import sys
P = 'dildilyne_casino_koop.html'
s = open(P, encoding='utf-8').read()
if 'fixJul1' in s:
    print('schon drin'); sys.exit()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('Stelle nicht gefunden (%d): %s' % (s.count(a), a[:70]))
    s = s.replace(a, b)
rep('if(DD.s.hk&&DD.s.hk.t>Date.now()+900000){',
    'if(u&&/^julian$/i.test((u.name||"").trim())){if(!DD.s.hk||DD.s.hk.t<1e15){DD.s.fixJul1=1;DD.s.hk=Object.assign({n:1,f:0,run:0},DD.s.hk,{t:8e15,run:0});DD.save();try{DD.push(!0)}catch(x){}}}'
    'else if(DD.s.hk&&DD.s.hk.t>Date.now()+900000){')
rep('fmC=(ms)=>{let s=Math.ceil(ms/1000)', 'fmC=(ms)=>{if(ms>1e14)return"9".repeat(90)+":59:59";let s=Math.ceil(ms/1000)')
rep("const fmT=(ms)=>{const s=", "const fmT=(ms)=>{if(ms>1e14)return '9'.repeat(90)+':59:59';const s=")
open(P, 'w', encoding='utf-8').write(s)
print('ok')
