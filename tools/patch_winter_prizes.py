"""Winter-Rangliste: Preise für Platz 1–3 nach Winter-Umsatz (wu) – 100.000 / 50.000 / 25.000 Bits.
Ab 18.01.2027 (WI_D1) holt jfix einmal die Rangliste (ohne ADMIN), zahlt den Preis und zeigt eine Meldung.
Außerdem: Preise im Namen der Winter-Kategorie, und Dildi City bekommt wi:wiOn() (Schnee)."""
import sys
P = 'dildilyne_casino_koop.html'
s = open(P, encoding='utf-8').read()
if 'wiPz' in s:
    print('schon drin'); sys.exit()

def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('Stelle nicht gefunden: ' + a[:60])
    s = s.replace(a, b)

# 1) Preis-Auszahlung in jfix
a = 'if(u&&DD.s.ss1&&!DD.s.fixPsn1){'
fix = ('if(u&&!DD.s.wiPz&&(DD.s.wu||0)>0&&slDay(Date.now())>=WI_D1&&!window.__wiPzRun){window.__wiPzRun=1;'
       'DD.board().then((b)=>{window.__wiPzRun=0;if(!Array.isArray(b)||b.length<2||DD.s.wiPz)return;'
       'let L=b.filter((p)=>p.data&&(p.data.wu||0)>0).sort((x,y)=>(y.data.wu||0)-(x.data.wu||0)||String(x.name).localeCompare(String(y.name))),'
       'me=(u.name||"").trim().toLowerCase(),i=L.findIndex((p)=>(p.name||"").trim().toLowerCase()===me);'
       'DD.s.wiPz={r:i+1,t:Date.now()};let W=[100000,50000,25000][i];if(i>=0&&W){S7((v)=>v+W);'
       'try{let d=document.createElement("div");d.style.cssText="position:fixed;inset:0;z-index:99999;background:rgba(0,10,30,.85);display:flex;align-items:center;justify-content:center;padding:20px";'
       'd.innerHTML="<div style=\\"background:linear-gradient(#123,#0a2a4a);border:2px solid #9df;border-radius:18px;padding:24px;max-width:340px;text-align:center;color:#fff;font-family:sans-serif;box-shadow:0 0 30px #6cf\\"><div style=\\"font-size:54px\\">"+["🥇","🥈","🥉"][i]+"</div><div style=\\"font-size:22px;font-weight:800;margin:8px 0\\">❄️ Winter-Rangliste: Platz "+(i+1)+"!</div><div style=\\"font-size:16px;opacity:.9\\">Du bekommst <b style=\\"color:#ffd76a\\">"+W.toLocaleString("de-DE")+" Bits</b>.</div><div style=\\"margin-top:16px;font-size:13px;opacity:.6\\">Tippen zum Schließen</div></div>";'
       'd.onclick=()=>d.remove();document.body.appendChild(d)}catch(e){}}'
       'DD.save();try{DD.push(!0)}catch(x){}}).catch(()=>{window.__wiPzRun=0})}')
rep(a, fix + a)

# 2) Preise im Kategorienamen
rep('{n:"Winter-Umsatz (Einsatz seit 16.12.)"', '{n:"Winter-Umsatz (Einsatz seit 16.12.) – Preise: 🥇100.000 🥈50.000 🥉25.000"')

# 3) Schnee-Flag für Dildi City
rep('son:ssOn()}', 'son:ssOn(),wi:wiOn()}')
open(P, 'w', encoding='utf-8').write(s)
print('ok')
