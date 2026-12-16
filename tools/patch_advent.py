"""Echter Adventskalender (16.12.2026): eigenes Fenster mit 24 Türchen (gemischt angeordnet).
Türchen 1..heute (Dezember-Datum, im Januar alle) kann man öffnen – auch verpasste; spätere sind zu („ab X.12.“).
Stand in DD.s.adv.o {n:1}. Bis 24.12. öffnet der Lobby-Knopf den Kalender statt des Tagesgeschenks, ab 25.12. wieder das
Winter-Geschenk (dort Knopf zum Kalender, solange Türchen zu sind). Winter-Erfolge wi1–wi4 zählen jetzt Türchen."""
import sys
P = 'dildilyne_casino_koop.html'
s = open(P, encoding='utf-8').read()
if 'function AdvCal' in s:
    print('schon drin'); sys.exit()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('Stelle nicht gefunden (%d): %s' % (s.count(a), a[:70]))
    s = s.replace(a, b)

cal = r'''function advToday(){let dt=new Date(SL_EPOCH+slDay(Date.now())*SL_DAY+43200000),mo=dt.getUTCMonth(),dd=dt.getUTCDate();return mo===11?Math.min(24,dd):mo===0?24:0}
function advO(){let s=DD.s||{};s.adv=Object.assign({o:{}},s.adv);return s.adv.o}
function advLeft(){if(!wiOn()||!DD.u)return 0;let t=advToday(),o=advO(),n=0;for(let i=1;i<=t;i++)if(!o[i])n++;return n}
function advCnt(d){return Object.keys(((d||{}).adv||{}).o||{}).length}
function advRoll(n){if(n===24)return{b:25000,p:2,t:"🎄 Heiligabend"};if(n===6)return{b:10000,p:1,t:"🎅 Nikolaus"};if(n===20)return{b:15000,p:0,t:"🕯️ 4. Advent"};if(n===13)return{b:13000,p:0,t:"🍀 Glückstürchen"};
 if(n===7||n===14||n===21)return{b:3000,p:1};let r=slR(slH("adv",DD.u?DD.u.name:"",n))();if(r<.08)return{b:12000,p:0,j:1,t:"💎 Jackpot"};return{b:2000+Math.round(r*8)*500,p:0}}
var ADV_ORD=[13,4,22,9,17,1,7,19,2,24,11,15,5,20,10,3,16,23,8,14,21,6,18,12];
function AdvCal(){let [open,setOpen]=K.useState(!1),[fx,setFx]=K.useState(null),[,rf]=K.useState(0);
 K.useEffect(()=>{let f=()=>{setOpen(!0);setFx(null)};addEventListener("ddAdv",f);return()=>removeEventListener("ddAdv",f)},[]);
 if(!open||!wiOn()||!DD.u)return null;let t=advToday(),o=advO(),left=advLeft();
 let snd=()=>{try{let a=window.__ddApi||{};if(a.muted)return;let c=a.ctx&&a.ctx();if(!c)return;[784,988,1175,1568].forEach((f,k)=>{let os=c.createOscillator(),g=c.createGain(),tt=c.currentTime+k*.08;os.type="sine";os.frequency.value=f;g.gain.setValueAtTime(.12,tt);g.gain.exponentialRampToValueAtTime(.001,tt+.5);os.connect(g);g.connect(c.destination);os.start(tt);os.stop(tt+.55)})}catch(e){}};
 let take=(n)=>{if(n>t||o[n])return;let g=advRoll(n);o[n]=1;if(n===24)DD.s.wh=1;if(g.b)try{window.__ddApi.pay(g.b)}catch(e){}if(g.p)DD.s.packs=(DD.s.packs||0)+g.p;DD.save();try{DD.push&&DD.push()}catch(e){}snd();setFx({n,g});rf((x)=>x+1);try{dispatchEvent(new Event("ddAdvUpd"))}catch(e){}};
 let door=(n,i)=>{let op=!!o[n],can=!op&&n<=t,g=op?advRoll(n):null,red=i%3!==1,big=n===24;
  return W("div",{key:n,onClick:()=>take(n),style:{position:"relative",width:150,height:118,perspective:700,cursor:can?"pointer":"default"},children:[
   W("div",{style:{position:"absolute",inset:0,borderRadius:10,background:"radial-gradient(circle,#3a2a08,#120c02)",border:"2px solid #8a6d1f",display:"flex",flexDirection:"column",alignItems:"center",justifyContent:"center",gap:2,boxShadow:"inset 0 0 18px #000"},children:g?[m("div",{key:"i",style:{fontSize:34},children:g.j?"💎":g.p&&n!==24?"🍾":n===24?"🎄":"💰"}),m("div",{key:"b",style:{fontFamily:"Impact, sans-serif",fontSize:15,color:"#FFE27A",textAlign:"center",lineHeight:1.1},children:wiGiftTxt(g)}),g.t?m("div",{key:"t",style:{fontSize:10,color:"#cfefff"},children:g.t}):null,m("div",{key:"n",style:{position:"absolute",left:6,top:3,fontSize:11,color:"rgba(255,226,122,.6)"},children:n})]:null}),
   W("div",{style:{position:"absolute",inset:0,borderRadius:10,transformOrigin:"left center",transition:"transform .9s cubic-bezier(.3,.7,.3,1)",transform:op?"rotateY(-112deg)":"none",backfaceVisibility:"hidden",background:big?"linear-gradient(145deg,#ffe27a,#b8860b)":red?"linear-gradient(145deg,#c62828,#6d0f0f)":"linear-gradient(145deg,#1f7a3a,#0b3d1c)",border:"2px solid "+(big?"#fff3c0":"#e8c766"),boxShadow:can?"0 0 18px rgba(255,226,122,.9)":"0 3px 8px rgba(0,0,0,.6)",animation:can?"advGlow 1.4s ease-in-out infinite":"none",opacity:n>t?.6:1,display:"flex",flexDirection:"column",alignItems:"center",justifyContent:"center",overflow:"hidden"},children:[
    m("div",{key:"s",style:{position:"absolute",left:0,right:0,top:0,height:14,background:"linear-gradient(#fff,#e6f3ff 60%,transparent)",borderRadius:"8px 8px 0 0",opacity:.9}}),
    m("div",{key:"n",style:{fontFamily:"Impact, Arial Black, sans-serif",fontSize:big?58:48,color:big?"#7a0f0f":"#fff6d0",textShadow:big?"0 0 8px #fff":"0 2px 0 rgba(0,0,0,.5),0 0 10px rgba(255,226,122,.5)",lineHeight:1},children:n}),
    m("div",{key:"k",style:{position:"absolute",right:8,top:"50%",width:7,height:7,borderRadius:"50%",background:"#ffe27a",boxShadow:"0 0 4px #000"}}),
    n>t?m("div",{key:"l",style:{fontSize:11,color:"#fff",marginTop:4},children:"🔒 ab "+n+".12."}):can?m("div",{key:"l",style:{fontSize:11,color:"#fff6d0",marginTop:4},children:n<t?"verpasst – öffnen!":"heute!"}):null]})]})};
 return W("div",{style:{position:"absolute",inset:-2000,zIndex:95,background:"rgba(2,8,20,.86)",display:"flex",alignItems:"center",justifyContent:"center"},onClick:(e)=>{if(e.target===e.currentTarget)setOpen(!1)},children:W("div",{style:{width:1040,borderRadius:22,border:"4px solid #e8c766",background:"radial-gradient(ellipse at 50% 0%,#2b4d2b 0%,#10241a 55%,#060d09 100%)",boxShadow:"0 0 50px rgba(255,226,122,.35)",padding:"16px 22px 18px",display:"flex",flexDirection:"column",alignItems:"center",gap:10,position:"relative"},children:[
  m("style",{key:"c",children:"@keyframes advGlow{0%,100%{filter:brightness(1)}50%{filter:brightness(1.25)}}@keyframes advPop{0%{transform:scale(.5);opacity:0}60%{transform:scale(1.12)}100%{transform:scale(1);opacity:1}}"}),
  m("button",{key:"x",onClick:()=>setOpen(!1),style:{position:"absolute",right:14,top:12,width:40,height:40,borderRadius:"50%",border:"1.5px solid #e8c766",background:"rgba(0,0,0,.5)",color:"#fff",fontSize:20,cursor:"pointer"},children:"×"}),
  m("div",{key:"h",style:{fontFamily:"Impact, sans-serif",fontSize:34,letterSpacing:"0.05em",color:"#fff6d0",textShadow:"0 0 10px #ffd76a,0 0 24px #c62828"},children:"🎄 DILDILYNE ADVENTSKALENDER 🎄"}),
  m("div",{key:"t",style:{fontSize:14,color:"#e8f8e0",fontFamily:"monospace"},children:fx?"🎉 Türchen "+fx.n+": "+wiGiftTxt(fx.g)+(fx.g.t?" – "+fx.g.t:""):left>0?"Heute ist Türchen "+t+" dran • noch "+left+" Türchen zum Öffnen – verpasste kannst du nachholen":t>=24?"Alle Türchen offen – Frohe Weihnachten! 🎅":"Alles offen für heute – morgen kommt Türchen "+(t+1)+"."}),
  m("div",{key:"g",style:{display:"grid",gridTemplateColumns:"repeat(6,150px)",gap:12},children:ADV_ORD.map(door)}),
  m("div",{key:"f",style:{fontSize:11,color:"rgba(232,248,224,.55)",fontFamily:"monospace"},children:"Nikolaus (6.), 4. Advent (20.) und Heiligabend (24.) sind besonders groß • Türchen gehen bis So 17.01. noch auf"})]})})}
'''
rep('function WiGift(){let [open,setOpen]=K.useState(!1),[pick,setPick]=K.useState(null),[,rf]=K.useState(0),d=wiDay(),s=DD.s||{},done=s.wg&&s.wg.d===d,I=wiGiftInfo(d);',
    cal + 'function WiGift(){let [rf0n,rf0]=K.useState(0);K.useEffect(()=>{let f=()=>rf0((x)=>x+1);addEventListener("ddAdvUpd",f);return()=>removeEventListener("ddAdvUpd",f)},[]);let [open,setOpen]=K.useState(!1),[pick,setPick]=K.useState(null),[,rf]=K.useState(0),d=wiDay(),s=DD.s||{},I=wiGiftInfo(d),done=I.adv?advLeft()===0:(s.wg&&s.wg.d===d);')
rep('onClick:()=>{setOpen(!0);setPick(done?s.wg.k:null)}', 'onClick:()=>{if(I.adv){dispatchEvent(new Event("ddAdv"));return}setOpen(!0);setPick(done?s.wg.k:null)}')
rep('children:done?"🎁 morgen wieder":(I.adv?"🎄 TÜRCHEN ÖFFNEN":"🎁 GESCHENK")', 'children:I.adv?(done?"🎄 Kalender ✓":"🎄 TÜRCHEN ÖFFNEN ("+advLeft()+")"):done?"🎁 morgen wieder":"🎁 GESCHENK"')
rep('m("div",{style:{fontSize:11,color:"rgba(207,239,255,.6)"},children:"Winter-Season bis So 17.01.',
    'advLeft()>0?m("button",{onClick:()=>{setOpen(!1);dispatchEvent(new Event("ddAdv"))},style:{height:40,padding:"0 18px",borderRadius:12,border:"2px solid #e8c766",background:"linear-gradient(180deg,#c62828,#6d0f0f)",color:"#fff",fontFamily:"Impact, sans-serif",fontSize:16,cursor:"pointer"},children:"🗓️ Adventskalender – noch "+advLeft()+" Türchen zu"}):null,m("div",{style:{fontSize:11,color:"rgba(207,239,255,.6)"},children:"Winter-Season bis So 17.01.')
rep('WI?m(WiPassBtn,{key:"wpb"}):null]', 'WI?m(WiPassBtn,{key:"wpb"}):null,WI?m(AdvCal,{key:"adv"}):null]')
# Erfolge auf Türchen umstellen
rep('["Erstes Türchen","1 Wintergeschenk geöffnet",(d)=>((d.wg||{}).n||0)>=1]', '["Erstes Türchen","1 Türchen oder Wintergeschenk geöffnet",(d)=>advCnt(d)>=1||((d.wg||{}).n||0)>=1]')
rep('["Adventsfan","10 Wintergeschenke geöffnet",(d)=>((d.wg||{}).n||0)>=10]', '["Adventsfan","10 Türchen im Adventskalender geöffnet",(d)=>advCnt(d)>=10]')
rep('["Ganzer Kalender","24 Wintergeschenke geöffnet",(d)=>((d.wg||{}).n||0)>=24]', '["Ganzer Kalender","Alle 24 Türchen geöffnet",(d)=>advCnt(d)>=24]')
rep('["Heiligabend","Am 24.12. das Geschenk geöffnet",(d)=>!!d.wh]', '["Heiligabend","Türchen 24 geöffnet",(d)=>!!d.wh||!!(((d.adv||{}).o||{})[24])]')
# Texte im Winter-Fenster
rep('"Jeden Tag 1 von 3 Geschenken öffnen (Knopf oben rechts). Heiligabend 25.000 Bits + Pack, Silvester 20.000, Neujahr 10.000 + 2 Packs, an Weihnachten ×2."',
    '"Echter Kalender mit 24 Türchen (Knopf oben rechts) – verpasste Türchen kannst du nachholen. Nikolaus, 4. Advent und Heiligabend (25.000 + 2 Packs) extra groß. Ab 25.12. täglich ein Winter-Geschenk (an Weihnachten ×2, Silvester 20.000, Neujahr 10.000 + 2 Packs)."')
open(P, 'w', encoding='utf-8').write(s)
print('ok')
