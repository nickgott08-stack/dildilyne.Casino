"""Winter-Update sichtbar machen (16.12.2026):
- Großer Knopf „❄️ WINTER-PASS“ oben in der Lobby (links vom Schild, gegenüber vom Geschenk), mit Stufe und Zahl der offenen Belohnungen.
- Einmaliges Fenster „❄️ WINTER-UPDATE“ (DD.s.updW1) mit allen Neuerungen und Knöpfen zum Winter-Pass / zur Rangliste."""
import sys
P = 'dildilyne_casino_koop.html'
s = open(P, encoding='utf-8').read()
if 'function WiNews' in s:
    print('schon drin'); sys.exit()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('Stelle nicht gefunden: ' + a[:60])
    s = s.replace(a, b)

btn = r'''function WiPassBtn(){let [,rf]=K.useState(0);K.useEffect(()=>{let iv=setInterval(()=>rf((x)=>x+1),4000);return()=>clearInterval(iv)},[]);
 if(!wiOn()||!DD.u)return null;let L=0,n=0;try{L=psLvl(psS().xp);n=psReady()}catch(e){}
 return m("button",{key:"wpb",onClick:()=>{try{window.__ddApi.go(13)}catch(e){}},className:"lbm",style:{position:"absolute",left:"calc(50% - 190px)",transform:"translateX(-100%)",top:14,zIndex:20,height:46,padding:"0 14px",borderRadius:14,border:"2px solid #bfefff",background:"linear-gradient(180deg,#3aa0e0,#0d3d78)",color:"#fff",fontFamily:"Impact, sans-serif",fontSize:16,letterSpacing:"0.04em",cursor:"pointer",boxShadow:"0 0 16px rgba(120,210,255,.8)",whiteSpace:"nowrap"},children:["❄️ WINTER-PASS · Stufe "+L,n>0?m("span",{key:"n",style:{marginLeft:8,background:"#7CFF6B",color:"#000",borderRadius:10,padding:"1px 7px",fontSize:14},children:n}):null]})}
function WiNews(){let [open,setOpen]=K.useState(!1),[sc,setSc]=K.useState(()=>Math.min(innerWidth/1280,innerHeight/720)),api=()=>window.__ddApi||{};
 K.useEffect(()=>{let f=()=>setSc(Math.min(innerWidth/1280,innerHeight/720));addEventListener("resize",f);let iv=setInterval(()=>{if(wiOn()&&DD.u&&DD.s&&DD.s.upd5&&!DD.s.updW1&&!window.__newsOpen&&!window.__ssOpen&&!DD.s.ssShow&&api().scene===2&&!document.hidden)setOpen(!0)},1500);return()=>{removeEventListener("resize",f);clearInterval(iv)}},[]);
 K.useEffect(()=>{window.__wiNewsOpen=open},[open]);
 if(!open)return null;
 let close=(go)=>{DD.s.updW1=1;DD.save();setOpen(!1);if(go!=null&&api().go)api().go(go)};
 let card=(ic,t,tx,bc)=>W("div",{key:t,style:{display:"flex",alignItems:"center",gap:14,borderRadius:16,padding:"10px 18px",background:"linear-gradient(135deg,rgba(40,90,150,.55),rgba(6,16,36,.9))",border:"2px solid "+(bc||"rgba(191,239,255,.6)")},children:[m("div",{style:{fontSize:38,width:48,textAlign:"center"},children:ic}),W("div",{style:{flex:1},children:[m("div",{style:{fontFamily:"Impact, Arial Black, sans-serif",fontSize:22,color:"#e8f8ff",letterSpacing:"0.04em"},children:t}),m("div",{style:{fontSize:12.5,color:"#cfe6ff",lineHeight:1.4,marginTop:2},children:tx})]})]});
 return m("div",{style:{position:"fixed",inset:0,zIndex:20000,background:"rgba(0,6,18,.82)",display:"flex",alignItems:"center",justifyContent:"center"},children:m("div",{style:{width:960,height:660,flexShrink:0,transform:"scale("+sc+")",transformOrigin:"center center"},children:W("div",{style:{width:960,height:660,boxSizing:"border-box",borderRadius:22,border:"3px solid #bfefff",background:"radial-gradient(ellipse at 50% 0%,#1d3a66 0%,#0a1428 60%,#030610 100%)",boxShadow:"0 0 60px rgba(140,220,255,.45)",padding:"18px 30px",fontFamily:"ui-monospace, monospace",color:"#fff",position:"relative",display:"flex",flexDirection:"column",gap:10},children:[
  m("button",{key:"x",onClick:()=>close(),style:{position:"absolute",right:14,top:12,width:40,height:40,borderRadius:"50%",border:"1.5px solid #bfefff",background:"rgba(0,0,0,.6)",color:"#fff",fontSize:20,cursor:"pointer"},children:"✕"}),
  W("div",{key:"h",style:{textAlign:"center"},children:[m("div",{style:{fontSize:13,letterSpacing:"0.45em",color:"#9fdcff"},children:"🎄 UPDATE 🎄"}),m("div",{style:{fontFamily:"Impact, Arial Black, sans-serif",fontSize:38,letterSpacing:"0.06em",color:"#f2fcff",textShadow:"0 0 10px #8fe3ff,0 0 24px #3bb8ff"},children:"❄️ WINTER-SEASON BIS SO 17.01. ❄️"})]}),
  card("❄️","WINTER-PASS – 25 STUFEN","Eigener Pass nur für den Winter: neue Rahmen (Eiskristall, Weihnachtslichter, Schneesturm, Nordlicht), Namensfarben, Titel, Bits und Packs. Aufgaben-Bits ×2. Verpasste Stufen aus Pass 1 kannst du im Tab 🎫 PASS 1 mit Bits kaufen. Knopf oben links in der Lobby.","#bfefff"),
  card("🎄","ADVENTSKALENDER","Jeden Tag 1 von 3 Geschenken öffnen (Knopf oben rechts). Heiligabend 25.000 Bits + Pack, Silvester 20.000, Neujahr 10.000 + 2 Packs, an Weihnachten ×2."),
  card("✖️","DOPPELTE BELOHNUNGEN","Die ganze Winter-Season gibt es in allen Minispielen und bei den Aufträgen in Dildi City doppelt so viel."),
  card("🏆","WINTER-RANGLISTE","Wer seit 16.12. am meisten einsetzt, gewinnt am 18.01.: 🥇 100.000 · 🥈 50.000 · 🥉 25.000 Bits. Rangliste → ❄️ Winter."),
  card("🌨️","SCHNEE IN DILDI CITY","Es schneit, alles ist weiß, der Brunnen ist zugefroren – und im Park steht ein großer Weihnachtsbaum."),
  W("div",{key:"b",style:{display:"flex",justifyContent:"center",gap:16,marginTop:"auto"},children:[m("button",{onClick:()=>close(13),style:{...mgB(320),height:56,fontSize:22,background:"linear-gradient(180deg,#3aa0e0,#0d3d78)",color:"#fff",border:"1.5px solid #bfefff"},children:"❄️ ZUM WINTER-PASS"}),m("button",{onClick:()=>close(7),style:{...mgB(240),height:56,fontSize:22},children:"🏆 RANGLISTE"}),m("button",{onClick:()=>close(),style:{...mgB(200),height:56,fontSize:22},children:"ALLES KLAR"})]})]})})})}
'''
rep('function PopHost(){', btn + 'function PopHost(){')
rep('m(UpdNews,{}),', 'm(UpdNews,{}),m(WiNews,{}),')
rep('WI?m(WiGift,{key:"wig"}):null]', 'WI?m(WiGift,{key:"wig"}):null,WI?m(WiPassBtn,{key:"wpb"}):null]')
rep('• Winter-Pass im Menü unter 🎫"', '• Winter-Pass: Knopf oben links ❄️"')
open(P, 'w', encoding='utf-8').write(s)
print('ok')
