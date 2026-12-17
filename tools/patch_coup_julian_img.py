"""Coup-Sperre Julian, Teil 2 (17.12.2026): Knopf „👀 Warum muss ich warten?“ im Coup-Fenster beim Warten – nur bei Julians
Riesen-Sperre. Tippen zeigt ein Bild (tools/img/coup_julian.jpg, eingebettet als JULIMG, über CFG.img ins Coup-Fenster)."""
import sys, base64
P = 'dildilyne_casino_koop.html'
s = open(P, encoding='utf-8').read()
if 'var JULIMG=' in s:
    print('schon drin'); sys.exit()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('Stelle nicht gefunden (%d): %s' % (s.count(a), a[:70]))
    s = s.replace(a, b)
b64 = base64.b64encode(open('tools/img/coup_julian.jpg', 'rb').read()).decode()
rep('var DACHIMG=', 'var JULIMG="data:image/jpeg;base64,' + b64 + '";\nvar DACHIMG=')
rep('JSON.stringify({n:s.n,t:s.t,f:s.f,ai:0,adm:hAdm,first:first,ab:ab})',
    'JSON.stringify({n:s.n,t:s.t,f:s.f,ai:0,adm:hAdm,first:first,ab:ab,img:(DD.u&&/^julian$/i.test((DD.u.name||"").trim())&&s.t>1e15)?JULIMG:0})')
btn = ("if(CFG&&CFG.img){const b=el('button','btn sm','👀 Warum muss ich warten?',card);b.style.marginTop='14px';"
       "b.onclick=()=>{const o=el('div','',null,document.body);o.style.cssText='position:fixed;inset:0;z-index:9999;background:rgba(0,0,0,.88);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;cursor:pointer';"
       "const i=el('img','',null,o);i.src=CFG.img;i.style.cssText='max-width:80vw;max-height:82vh;border-radius:16px;border:3px solid #D4AF37;box-shadow:0 0 40px rgba(255,226,122,.5)';"
       "el('div','','Tippen zum Schließen',o).style.cssText='color:#fff;font-size:14px;opacity:.7';o.onclick=()=>o.remove()}}\\n   ")
rep("if(S.adm){const b=el('button','link','⏩ Admin: Cooldown überspringen',card);", btn + "if(S.adm){const b=el('button','link','⏩ Admin: Cooldown überspringen',card);")
open(P, 'w', encoding='utf-8').write(s)
print('ok')
