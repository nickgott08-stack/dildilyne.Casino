"""Winter-Season Extras (16.12.2026):
- Weihnachtsmusik in der Lobby (selbst erzeugt per WebAudio, gemeinfreie Lieder: Jingle Bells, We Wish You a Merry Christmas,
  Stille Nacht). Nur im Winter, nur in der Lobby, aus bei 🔇; Schalter im ☰-Menü (localStorage dd_wimus).
- Winter-Erfolge (Gruppe "wi", 9 Stück), zählen nicht für die Dildilyne-Legende; Gruppe nur sichtbar im Winter oder wenn man einen hat.
"""
import sys
P = 'dildilyne_casino_koop.html'
s = open(P, encoding='utf-8').read()
if 'function WiMusic' in s:
    print('schon drin'); sys.exit()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('Stelle nicht gefunden (%d): %s' % (s.count(a), a[:70]))
    s = s.replace(a, b)

music = r'''var WIM_S=[
 {b:.4,j:1,m:[[64,1],[64,1],[64,2],[64,1],[64,1],[64,2],[64,1],[67,1],[60,1.5],[62,.5],[64,4],[65,1],[65,1],[65,1.5],[65,.5],[65,1],[64,1],[64,1],[64,.5],[64,.5],[64,1],[62,1],[62,1],[64,1],[62,2],[67,2],[64,1],[64,1],[64,2],[64,1],[64,1],[64,2],[64,1],[67,1],[60,1.5],[62,.5],[64,4],[65,1],[65,1],[65,1],[65,1],[65,1],[64,1],[64,1],[64,.5],[64,.5],[67,1],[67,1],[65,1],[62,1],[60,4]],
  bs:[[48,4],[48,4],[48,4],[48,4],[53,4],[48,4],[50,4],[43,4],[48,4],[48,4],[48,4],[48,4],[53,4],[48,4],[43,4],[48,4]]},
 {b:.42,m:[[62,1],[67,1],[67,.5],[69,.5],[67,.5],[66,.5],[64,1],[64,1],[64,1],[69,1],[69,.5],[71,.5],[69,.5],[67,.5],[66,1],[62,1],[62,1],[71,1],[71,.5],[72,.5],[71,.5],[69,.5],[67,1],[64,1],[62,.5],[62,.5],[64,1],[69,1],[66,1],[67,3]],
  bs:[[0,1],[43,3],[48,3],[45,3],[50,3],[47,3],[52,3],[50,3],[43,3]]},
 {b:.55,m:[[67,1.5],[69,.5],[67,1],[64,3],[67,1.5],[69,.5],[67,1],[64,3],[74,2],[74,1],[71,3],[72,2],[72,1],[67,3],[69,2],[69,1],[72,1.5],[71,.5],[69,1],[67,1.5],[69,.5],[67,1],[64,3],[69,2],[69,1],[72,1.5],[71,.5],[69,1],[67,1.5],[69,.5],[67,1],[64,3],[74,2],[74,1],[77,1.5],[74,.5],[71,1],[72,3],[76,3],[72,1],[67,1],[64,1],[67,1.5],[65,.5],[62,1],[60,6]],
  bs:[[48,6],[48,6],[43,6],[48,6],[53,6],[48,6],[53,6],[48,6],[43,6],[48,6],[48,3],[43,3],[48,6]]}];
function wimNote(c,G,n,d,t,mel){let f=440*Math.pow(2,(n-69)/12),o=c.createOscillator(),g=c.createGain(),v=mel?.07:.045,L=mel?Math.min(1.6,d+.5):d*.95;o.type=mel?"sine":"triangle";o.frequency.value=f;g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+.01);g.gain.exponentialRampToValueAtTime(.0001,t+L);o.connect(g);g.connect(G);o.start(t);o.stop(t+L+.05);
 if(mel){let o2=c.createOscillator(),g2=c.createGain();o2.type="sine";o2.frequency.value=f*4;g2.gain.setValueAtTime(.0001,t);g2.gain.exponentialRampToValueAtTime(v*.25,t+.005);g2.gain.exponentialRampToValueAtTime(.0001,t+.25);o2.connect(g2);g2.connect(G);o2.start(t);o2.stop(t+.3)}}
var WIM_NB=null;function wimJing(c,G,t){if(!WIM_NB){WIM_NB=c.createBuffer(1,c.sampleRate*.15|0,c.sampleRate);let a=WIM_NB.getChannelData(0);for(let i=0;i<a.length;i++)a[i]=(Math.random()*2-1)*Math.pow(1-i/a.length,3)}let s=c.createBufferSource(),f=c.createBiquadFilter(),g=c.createGain();s.buffer=WIM_NB;f.type="highpass";f.frequency.value=6000;g.gain.value=.05;s.connect(f);f.connect(g);g.connect(G);s.start(t)}
function wimOn(){try{return localStorage.getItem("dd_wimus")!=="0"}catch(e){return!0}}
function WiMusic(){K.useEffect(()=>{let st={on:0,si:0,mi:0,bi:0,mt:0,bt:0,g:null,c:null};
 let want=()=>{let a=window.__ddApi||{};return wiOn()&&DD.u&&wimOn()&&!a.muted&&a.scene===2&&!document.hidden};
 let tick=()=>{try{let a=window.__ddApi||{};if(!want()){if(st.on&&st.g){let g=st.g;g.gain.setTargetAtTime(0,st.c.currentTime,.15);setTimeout(()=>{try{g.disconnect()}catch(e){}},900)}st.on=0;st.g=null;return}
  let c=a.ctx&&a.ctx();if(!c||c.state!=="running")return;
  if(!st.on){st.on=1;st.c=c;st.g=c.createGain();st.g.gain.value=1;st.g.connect(c.destination);st.mi=st.bi=0;st.mt=st.bt=c.currentTime+.3}
  let S=WIM_S[st.si],end=c.currentTime+.8;
  while(st.mi<S.m.length&&st.mt<end){let [n,d]=S.m[st.mi++];wimNote(c,st.g,n,d*S.b,st.mt,1);st.mt+=d*S.b}
  while(st.bi<S.bs.length&&st.bt<end){let [n,d]=S.bs[st.bi++];if(n)wimNote(c,st.g,n,d*S.b,st.bt,0);if(S.j)for(let k=0;k<d;k++)wimJing(c,st.g,st.bt+k*S.b);st.bt+=d*S.b}
  if(st.mi>=S.m.length&&st.bi>=S.bs.length&&c.currentTime>Math.max(st.mt,st.bt)+2){st.si=(st.si+1)%WIM_S.length;st.mi=st.bi=0;st.mt=st.bt=c.currentTime+.3}}catch(e){}};
 let iv=setInterval(tick,200);return()=>clearInterval(iv)},[]);return null}
function WiMusTg(){let [,rf]=K.useState(0);if(!wiOn())return null;let on=wimOn();
 return m("button",{onClick:()=>{try{localStorage.setItem("dd_wimus",on?"0":"1")}catch(e){}rf((x)=>x+1)},style:{height:38,borderRadius:8,border:"1px solid #bfefff",background:"rgba(20,50,80,.85)",color:"#e8f8ff",fontFamily:"monospace",fontSize:13,cursor:"pointer"},children:on?"🎵 WEIHNACHTSMUSIK: AN":"🔕 WEIHNACHTSMUSIK: AUS"})}
'''
rep('function PopHost(){', music + 'function PopHost(){')
rep('m(WiNews,{}),', 'm(WiNews,{}),m(WiMusic,{}),')
rep('m(PopToggle,{bits:P.bits,pay:P.pay}),', 'm(WiMusTg,{}),m(PopToggle,{bits:P.bits,pay:P.pay}),')

# Winter-Erfolge
ach = ('[["wi","❄️ Winter-Season",[["Erstes Türchen","1 Wintergeschenk geöffnet",(d)=>((d.wg||{}).n||0)>=1],'
       '["Adventsfan","10 Wintergeschenke geöffnet",(d)=>((d.wg||{}).n||0)>=10],'
       '["Ganzer Kalender","24 Wintergeschenke geöffnet",(d)=>((d.wg||{}).n||0)>=24],'
       '["Heiligabend","Am 24.12. das Geschenk geöffnet",(d)=>!!d.wh],'
       '["Weihnachtself","Winter-Pass Stufe 10",(d)=>((d.wps||{}).xp||0)>=10*PS_XP],'
       '["Schneekönig","Winter-Pass Stufe 25 (alle)",(d)=>((d.wps||{}).xp||0)>=25*PS_XP],'
       '["Glühwein-Zocker","100.000 Bits Winter-Umsatz",(d)=>(d.wu||0)>=100000],'
       '["Winter-Highroller","1.000.000 Bits Winter-Umsatz",(d)=>(d.wu||0)>=1000000],'
       '["Auf dem Treppchen","Platz 1–3 der Winter-Rangliste",(d)=>((d.wiPz||{}).r||0)>=1&&d.wiPz.r<=3]]]]'
       '.forEach((G)=>G[2].forEach((a,i)=>ACH.push({id:G[0]+(i+1),g:G[0],gn:G[1],n:a[0],t:a[1],f:a[2]})));\n')
rep('ACH.push({id:"leg1"', ach + 'ACH.push({id:"leg1"')
rep('f:(d)=>ACH.every((a)=>a.id==="leg1"||', 'f:(d)=>ACH.every((a)=>a.id==="leg1"||a.g==="wi"||')
rep('var ACH_B={', 'var ACH_B={wi1:1000,wi2:5000,wi3:15000,wi4:5000,wi5:5000,wi6:20000,wi7:5000,wi8:25000,wi9:10000,')
rep('"st","sp","nq"];', '"st","sp","nq"];if(wiOn()||ACH.some((a)=>a.g==="wi"&&have[a.id]))gs.splice(1,0,"wi");')
rep('s.wg={d,k,n:((s.wg&&s.wg.n)||0)+1};', 's.wg={d,k,n:((s.wg&&s.wg.n)||0)+1};if(d===8)s.wh=1;')
# Winter-Fenster: Hinweis auf Musik + Erfolge
rep('"Es schneit, alles ist weiß, der Brunnen ist zugefroren – und im Park steht ein großer Weihnachtsbaum."',
    '"Es schneit, alles ist weiß, der Brunnen ist zugefroren – und im Park steht ein großer Weihnachtsbaum. Neu: 9 Winter-Erfolge (🏅 ERFOLGE) und Weihnachtsmusik in der Lobby (abschaltbar im ☰-Menü)."')
open(P, 'w', encoding='utf-8').write(s)
print('ok')
