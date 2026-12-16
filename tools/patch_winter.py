"""Winter-Season (Nick, 15.12.2026): keine Season 2, sondern eine Winterpause vom Mi 16.12. bis So 17.01.
- Sigma-Pass 1 wird nicht automatisch weggeworfen: im Winter gibt es den Tab „🎫 PASS 1“. Schon erreichte Stufen sind gratis
  abholbar, verpasste Stufen kann man mit Bits nachkaufen (teuer: Bits ×2, Packs 20.000, Kosmetik 4.500–20.000).
- Winter-Pass (25 Stufen) mit Winter-Belohnungen (Eis-/Lichter-/Schneesturm-/Nordlicht-Rahmen, Frost/Zuckerstange/Polarlicht,
  Titel Frostbeule … Winter-Legende). Tages-/Wochenaufgaben laufen weiter, Bits der Aufgaben ×2.
- Doppelte Belohnung die ganze Winterzeit: Wochen-Faktor fest ×2 (Minispiele, Dildi City), Tagestausch unbegrenzt.
- Adventskalender / Winter-Geschenk: jeden Tag 1 von 3 Geschenken wählen (Glück), 4. Advent ×3, Heiligabend, Weihnachten,
  Silvester und Neujahr extra.
- Winterlook in der Lobby: Schneeflocken statt goldener Funken, vereistes Neon-Schild mit Schneehaube und Eiszapfen, Lichterkette.
- Winter-Rangliste: Einsatz (Umsatz) seit 16.12. in Slots, Blackjack, Roulette, Poker, Pferden, Wetten (DD.s.wu).
Nach dem Winter (ab Mo 18.01.) startet Pass 2 ganz normal.
"""
import re
import sys
P = 'dildilyne_casino_koop.html'
s = open(P, encoding='utf-8').read()
if 'function wiOn(' in s:
    print('schon drin'); sys.exit()


def rep(a, b, n=1):
    """exact match, or with any whitespace (line breaks) where the pattern has spaces"""
    global s
    c = s.count(a)
    if c == n:
        s = s.replace(a, b)
        return
    rx = re.compile(r'\s+'.join(re.escape(x) for x in re.split(r' +', a)))
    c2 = len(rx.findall(s))
    if c2 != n:
        sys.exit('Stelle %dx erwartet, %dx/%dx gefunden: %r' % (n, c, c2, a[:90]))
    s = rx.sub(lambda m: b, s)


# ---------- Zeitraum ----------
rep('function psNow(now){let d=slDay(now==null?Date.now():now);if(d<PS_D0)return{p:-1,d0:PS_D0-d};let dp=d-PS_D0,p=Math.floor(dp/PS_LEN),din=dp%PS_LEN;return{p,din,wk:Math.floor(din/7),left:PS_LEN-din}}',
    '/* Winter-Season: Mi 16.12. (Tag 40) bis So 17.01. (Tag 72), danach Pass 2 */ var WI_D0=PS_D0+PS_LEN,WI_D1=WI_D0+33;'
    'function wiOn(now){let d=slDay(now==null?Date.now():now);return d>=WI_D0&&d<WI_D1}'
    'function wiDay(){return slDay(Date.now())-WI_D0}'
    'function psNow(now){let d=slDay(now==null?Date.now():now);if(d<PS_D0)return{p:-1,d0:PS_D0-d};'
    'if(d>=WI_D0&&d<WI_D1){let din=d-WI_D0;return{p:99,wi:1,din,wk:Math.floor(din/7),left:WI_D1-d}}'
    'let dp=d<WI_D0?d-PS_D0:d-WI_D1+PS_LEN,p=Math.floor(dp/PS_LEN),din=dp%PS_LEN;return{p,din,wk:Math.floor(din/7),left:PS_LEN-din}}')
# ×2 the whole winter (week factor 5), the day keeps counting (daily limits of the stock market reset)
rep('function ssW(){try{let n=psNow();return n.p<0?0:Math.min(4,n.wk)}catch(e){return 0}} function ssDay(){try{let n=psNow();return n.p<0?0:n.din}catch(e){return 0}}',
    'function ssW(){try{let n=psNow();return n.wi?4:n.p<0?0:Math.min(4,n.wk)}catch(e){return 0}} function ssDay(){try{let n=psNow();return n.wi?30+n.din:n.p<0?0:n.din}catch(e){return 0}}')

# ---------- Pass: Winter-Pass + Pass 1 behalten ----------
rep('let q=s.ps=Object.assign({p:-1,xp:0,rc:{},d:{id:""},w:{id:""},dc:{},wc:{}},s.ps);',
    'let PK=N.wi?"wps":"ps",q=s[PK]=Object.assign({p:-1,xp:0,rc:{},d:{id:""},w:{id:""},dc:{},wc:{}},s[PK]);')
rep('return psPick(PS_DAY,3,"psd_"+N.p+"_"+N.din).map((t)=>Object.assign({xp:PS_DXP,b:PS_DB},t))',
    'return psPick(PS_DAY,3,"psd_"+N.p+"_"+N.din).map((t)=>Object.assign({xp:PS_DXP,b:PS_DB},t)).map((t)=>N.wi?Object.assign({},t,{b:t.b*2}):t)')
rep('return psPick(PS_WEEK,6,"psw_"+N.p+"_"+N.wk)',
    'return psPick(PS_WEEK,6,"psw_"+N.p+"_"+N.wk).map((t)=>N.wi?Object.assign({},t,{b:(t.b||0)*2}):t)')
rep('function psLvl(xp){return Math.min(PS_MAX,', 'function psLvl(xp){return Math.min(psTrack().length,')
rep('function psTrack(){if(PS_TRACK)return PS_TRACK;',
    'function psTrack(){return psNow().wi?psWiTrack():psTrack1()}\n'
    'var PS_WTRACK=null; function psWiTrack(){if(PS_WTRACK)return PS_WTRACK;let B=(v)=>({k:"bits",v}),K2=(v)=>({k:"pack",v});'
    'return PS_WTRACK=[{k:"ti",id:"tw1"},B(2000),{k:"nc",id:"nw1"},K2(1),{k:"fr",id:"fw1"},B(3000),{k:"ti",id:"tw2"},B(4000),K2(1),{k:"nc",id:"nw2"},'
    'B(5000),{k:"fr",id:"fw2"},K2(2),{k:"ti",id:"tw3"},B(6000),{k:"nc",id:"nw3"},B(7500),K2(2),{k:"ti",id:"tw4"},{k:"fr",id:"fw3"},'
    'B(10000),K2(3),B(12500),B(15000),{k:"fr",id:"fw4",x:[{k:"ti",id:"tw5"},{k:"nc",id:"nw4"}]}]}\n'
    '/* verpasste Stufe aus Pass 1 im Winter nachkaufen (teuer) */ function psBuyPrice(r,l){return r.k==="bits"?r.v*2:r.k==="pack"?r.v*20000:Math.round((2000+l*160)*2/500)*500}\n'
    'function psTrack1(){if(PS_TRACK)return PS_TRACK;')
rep('function psAvOrder(){',
    'Object.assign(PS_FR,{fw1:{n:"Eiskristall",b:"3px solid #bfefff",sh:"0 0 12px #8fe3ff,0 0 4px #fff inset"},'
    'fw2:{n:"Weihnachtslichter",b:"3px solid #ff3b3b",sh:"0 0 12px #ff3b3b",an:"psXmas 1.6s steps(1) infinite"},'
    'fw3:{n:"Schneesturm",b:"3px solid #ffffff",sh:"0 0 14px #fff,0 0 26px rgba(160,220,255,.8)",an:"psSnowF 2.2s ease-in-out infinite"},'
    'fw4:{n:"Nordlicht",b:"4px solid #7cffcb",sh:"0 0 16px #7cffcb,0 0 32px rgba(140,90,255,.7)",an:"psAur 3s ease-in-out infinite"}});'
    'Object.assign(PS_NC,{nw1:{n:"Frost",c:"#bff3ff",sh:"0 0 8px rgba(140,220,255,.9)"},nw2:{n:"Zuckerstange",g:"repeating-linear-gradient(90deg,#ff3b3b 0 6px,#ffffff 6px 12px)"},'
    'nw3:{n:"Polarlicht",g:"linear-gradient(90deg,#7cffcb,#3bd6ff,#b388ff,#7cffcb)",sh:"0 0 8px rgba(124,255,203,.6)"},'
    'nw4:{n:"Eiskristall",g:"linear-gradient(90deg,#ffffff,#9fe8ff,#ffffff,#c9f6ff)",sh:"0 0 10px rgba(180,240,255,.95)"}});'
    'Object.assign(PS_TI,{tw1:"Frostbeule",tw2:"Weihnachtself",tw3:"Eiskalter Zocker",tw4:"Schneekönig",tw5:"Winter-Legende"});\n'
    'function psAvOrder(){')
rep('st.id="psCss";st.textContent="',
    'st.id="psCss";st.textContent="@keyframes psXmas{0%{border-color:#ff3b3b;box-shadow:0 0 12px #ff3b3b}33%{border-color:#3bff6a;box-shadow:0 0 12px #3bff6a}66%{border-color:#ffd24d;box-shadow:0 0 12px #ffd24d}}'
    '@keyframes psSnowF{0%,100%{box-shadow:0 0 10px #fff,0 0 20px rgba(160,220,255,.6)}50%{box-shadow:0 0 18px #fff,0 0 34px rgba(160,220,255,1)}}'
    '@keyframes psAur{0%,100%{border-color:#7cffcb;box-shadow:0 0 16px #7cffcb,0 0 30px rgba(140,90,255,.6)}50%{border-color:#b388ff;box-shadow:0 0 18px #b388ff,0 0 34px rgba(60,214,255,.8)}}')

# PassScreen
rep('let [tab,setTab]=K.useState("auf"),[,rf]=K.useState(0),[msg,setMsg]=K.useState(""),[pop,setPop]=K.useState(null),',
    'let [tab,setTab]=K.useState("auf"),[,rf]=K.useState(0),[msg,setMsg]=K.useState(""),[pop,setPop]=K.useState(null),[bq,setBq]=K.useState(0),')
rep('children:L>=PS_MAX?"MAXIMALE STUFE ERREICHT • "', 'children:L>=T.length?"MAXIMALE STUFE ERREICHT • "')
rep('m("div",{style:{width:(L>=PS_MAX?100:', 'm("div",{style:{width:(L>=T.length?100:')
rep('N.p<0?"Pass 1 startet mit Saison 2 der Sigma Liga":"Pass "+(N.p+1)+" • noch "',
    'N.wi?"❄️ WINTER-PASS • noch "+N.left+" Tag"+(N.left===1?"":"e")+" • 25 Stufen • Aufgaben-Bits ×2 • Pass 1 verpasst? → Tab 🎫 PASS 1":N.p<0?"Pass 1 startet mit Saison 2 der Sigma Liga":"Pass "+(N.p+1)+" • noch "')
rep('[["auf","📋 AUFGABEN"],["stu","⭐ PASS-STUFEN"],["pro","👤 MEIN PROFIL"]].map(',
    '[["auf","📋 AUFGABEN"],["stu",N.wi?"❄️ WINTER-STUFEN":"⭐ PASS-STUFEN"],...(N.wi?[["p1","🎫 PASS 1"]]:[]),["pro","👤 MEIN PROFIL"]].map(')
rep('if(N.wk===4)wl=PS_LEN-N.din;', 'if(N.wk===4)wl=N.wi?N.left:PS_LEN-N.din;')
rep('background:l===50?"linear-gradient(160deg,rgba(160,240,255,.25),rgba(0,0,0,.6))"',
    'background:l===T.length?"linear-gradient(160deg,rgba(160,240,255,.25),rgba(0,0,0,.6))"')
# tab "PASS 1" in winter: reached levels free, missed levels for Bits (tap twice)
rep(' if(tab==="stu"){body=W("div",{key:"stu",className:"slsc"',
    ' if(tab==="p1"&&N.wi){let q1=DD.s.ps=Object.assign({p:-1,xp:0,rc:{}},DD.s.ps),T1=psTrack1(),L1=q1.p===0?Math.min(PS_MAX,Math.floor((q1.xp||0)/PS_XP)):0;'
    'let get1=(l)=>{let r=T1[l-1];if(q1.rc[l])return setMsg("✔ Stufe "+l+" hast du schon: "+psItemName(r));let pr=l<=L1?0:psBuyPrice(r,l);'
    'if(pr>0&&bq!==l){setBq(l);return setMsg("Stufe "+l+": "+psItemName(r)+" – kostet "+fmN(pr)+" Bits. Nochmal tippen zum Kaufen.")}'
    'if(pr>P.bits){setBq(0);return setMsg("💸 Zu wenig Bits – du brauchst "+fmN(pr))}'
    'if(pr>0)P.pay(-pr);q1.rc=Object.assign({},q1.rc,{[l]:1});let ex=grant(r);(r.x||[]).forEach(grant);setBq(0);DD.save();ding();'
    'setMsg((pr>0?"🛒 Gekauft – ":"🎁 Abgeholt – ")+"Stufe "+l+": "+psItemName(r)+(ex?" "+ex:""));rf((x)=>x+1)};'
    'body=W("div",{key:"p1",className:"slsc",style:{position:"absolute",left:30,right:30,top:200,bottom:16,overflowY:"auto",display:"grid",gridTemplateColumns:"repeat(10,1fr)",gap:8,alignContent:"start",paddingRight:6},children:['
    'm("div",{key:"inf",style:{gridColumn:"1 / -1",fontSize:13,color:"#bff3ff",textAlign:"center",lineHeight:1.5},children:"Pass 1 ist vorbei – du hattest Stufe "+L1+". Erreichte Stufen holst du gratis ab, verpasste kannst du im Winter mit Bits nachkaufen (bis 17.01.)."}),'
    '...T1.map((r,i)=>{let l=i+1,cl=q1.rc[l],free=l<=L1,pr=free?0:psBuyPrice(r,l),pk=bq===l;'
    'return W("div",{key:l,onClick:()=>get1(l),title:psItemName(r),style:{height:126,borderRadius:12,cursor:"pointer",position:"relative",display:"flex",flexDirection:"column",alignItems:"center",justifyContent:"center",gap:3,padding:4,'
    'background:cl?"rgba(124,255,107,.08)":free?"rgba(255,226,122,.15)":pk?"rgba(120,200,255,.25)":"rgba(255,255,255,.04)",border:"2px solid "+(cl?"rgba(124,255,107,.5)":free?"#FFE27A":pk?"#9fe8ff":"rgba(255,255,255,.12)"),animation:free&&!cl?"slGlow 1.4s infinite":"none"},children:['
    'm("div",{style:{position:"absolute",top:3,left:6,fontFamily:"Impact, sans-serif",fontSize:13,color:free?"#FFE27A":"#aaa"},children:l}),cl?m("div",{style:{position:"absolute",top:3,right:6,fontSize:12,color:"#7CFF6B"},children:"✔"}):null,'
    'psIcon(r,40),m("div",{style:{fontSize:9.5,textAlign:"center",color:"#e8e0cc",lineHeight:1.2,maxHeight:24,overflow:"hidden"},children:psItemName(r).replace(/^(Profilbild|Rahmen|Namensfarbe|Titel|Skin): /,"")}),'
    'cl?null:m("div",{style:{fontSize:10,fontWeight:900,color:free?"#7CFF6B":pk?"#9fe8ff":"#FFE27A"},children:free?"GRATIS":pk?"KAUFEN?":fmN(pr)})]})})]});'
    'if(msg)body=[body,m("div",{key:"m",style:{position:"absolute",left:0,right:0,bottom:4,textAlign:"center",fontSize:13,fontWeight:800,color:"#7CFF6B",textShadow:"0 0 6px #000"},children:msg})]}\n'
    ' if(tab==="stu"){body=W("div",{key:"stu",className:"slsc"')

# ---------- Winter-Rangliste: Einsatz seit 16.12. ----------
rep('function bxWager(n){try{if(!ssOn()||!DD.u||!(n>0))return;let s=DD.s;',
    'function bxWager(n){try{if(!ssOn()||!DD.u||!(n>0))return;let s=DD.s;if(wiOn())s.wu=Math.round((s.wu||0)+n);')
rep('return[{t:"🏆 Meisterschaft",ch:1,c:[{n:"Wer hat am häufigsten Platz 1?",f:(p)=>0,u:"",ch:1}]},',
    'return[{t:"🏆 Meisterschaft",ch:1,c:[{n:"Wer hat am häufigsten Platz 1?",f:(p)=>0,u:"",ch:1}]},'
    '...(wiOn()||(slDay(Date.now())>=WI_D0&&slDay(Date.now())<WI_D1+14)?[{t:"❄️ Winter",c:[{n:"Winter-Umsatz (Einsatz seit 16.12.)",f:(p)=>p.data.wu||0,u:" Bits"}]}]:[]),')
rep('if(/Spielzeit|Pleiten|Höchststand|Vermögen|Fischmarkt/.test(c.n))return;', 'if(/Spielzeit|Pleiten|Höchststand|Vermögen|Fischmarkt|Winter/.test(c.n))return;')

# ---------- Adventskalender / Winter-Geschenk ----------
GIFT = r'''
/* ===================== WINTER: Adventskalender / Winter-Geschenk ===================== */
function wiGiftInfo(d){let dt=new Date(SL_EPOCH+(WI_D0+d)*SL_DAY+43200000),dd=dt.getUTCDate(),mo=dt.getUTCMonth(),adv=mo===11&&dd<=24;
 let sp={4:{t:"🕯️ 4. ADVENT – alles ×3",x:3},8:{t:"🎄 HEILIGABEND",fix:[25000,1]},9:{t:"🎅 1. WEIHNACHTSTAG – ×2",x:2},10:{t:"🎅 2. WEIHNACHTSTAG – ×2",x:2},15:{t:"🎆 SILVESTER",fix:[20000,0]},16:{t:"🥂 NEUJAHR",fix:[10000,2]}}[d]||{};
 return{t:sp.t||(adv?"🎄 ADVENTSKALENDER – TÜRCHEN "+dd:"🎁 WINTER-GESCHENK – "+dd+"."+(mo+1)+"."),x:sp.x||1,fix:sp.fix||null,adv}}
function wiRoll(d,k){let I=wiGiftInfo(d),r=slR(slH("wig",DD.u?DD.u.name:"",d,k))();if(I.fix)return{b:I.fix[0],p:I.fix[1]};
 if(r<.05)return{b:15000*I.x,p:0,j:1};if(r<.15)return{b:0,p:I.x};if(r<.40)return{b:5000*I.x,p:0};return{b:(1000+Math.round(r*2000/100)*100)*I.x,p:0}}
function wiGiftTxt(g){return[g.b?fmN(g.b)+" Bits":"",g.p?g.p+"× Fläschchen-Pack":""].filter(Boolean).join(" + ")}
function WiGift(){let [open,setOpen]=K.useState(!1),[pick,setPick]=K.useState(null),[,rf]=K.useState(0),d=wiDay(),s=DD.s||{},done=s.wg&&s.wg.d===d,I=wiGiftInfo(d);
 if(!wiOn()||!DD.u)return null;
 let take=(k)=>{if(done||pick!=null)return;let g=wiRoll(d,k);s.wg={d,k,n:((s.wg&&s.wg.n)||0)+1};if(g.b)try{window.__ddApi.pay(g.b)}catch(e){}if(g.p)s.packs=(s.packs||0)+g.p;DD.save();try{DD.push&&DD.push()}catch(e){}setPick(k);rf((x)=>x+1)};
 let btn=m("button",{key:"wgb",onClick:()=>{setOpen(!0);setPick(done?s.wg.k:null)},className:"lbm",style:{position:"absolute",left:"calc(50% + 190px)",top:14,zIndex:20,height:46,padding:"0 14px",borderRadius:14,border:"2px solid "+(done?"rgba(191,239,255,.5)":"#bfefff"),background:done?"rgba(10,30,50,.7)":"linear-gradient(180deg,#d62f2f,#7a0f0f)",color:"#fff",fontFamily:"Impact, sans-serif",fontSize:16,letterSpacing:"0.04em",cursor:"pointer",boxShadow:done?"none":"0 0 16px rgba(255,80,80,.8)",animation:done?"none":"slGlow 1.2s infinite"},children:done?"🎁 morgen wieder":(I.adv?"🎄 TÜRCHEN ÖFFNEN":"🎁 GESCHENK")});
 if(!open)return btn;
 let gifts=[0,1,2].map((k)=>{let g=(done||pick!=null)?wiRoll(d,k):null,me=(done?s.wg.k:pick)===k;
  return W("div",{key:k,onClick:()=>take(k),style:{width:190,height:210,borderRadius:18,cursor:done||pick!=null?"default":"pointer",display:"flex",flexDirection:"column",alignItems:"center",justifyContent:"center",gap:10,background:me?"linear-gradient(160deg,rgba(255,226,122,.35),rgba(0,0,0,.6))":"linear-gradient(160deg,rgba(191,239,255,.16),rgba(0,0,0,.6))",border:"3px solid "+(me?"#FFE27A":"rgba(191,239,255,.6)"),opacity:g&&!me?.55:1,boxShadow:me?"0 0 24px rgba(255,226,122,.8)":"0 0 14px rgba(140,220,255,.4)"},children:[
   m("div",{style:{fontSize:78,animation:g?"none":"wiWob "+(1.4+k*.2)+"s ease-in-out infinite"},children:g?(g.j?"💎":g.p&&!g.b?"🍾":"💰"):["🎁","🎀","🎁"][k]}),
   m("div",{style:{fontFamily:"Impact, sans-serif",fontSize:g?20:16,color:me?"#FFE27A":"#e8f8ff",textAlign:"center",padding:"0 8px"},children:g?wiGiftTxt(g):"Geschenk "+(k+1)}),me?m("div",{style:{fontSize:12,color:"#7CFF6B",fontWeight:900},children:"DEINS!"}):null]})});
 return W(K.Fragment,{children:[btn,W("div",{key:"wgo",onClick:(e)=>{if(e.target===e.currentTarget)setOpen(!1)},style:{position:"absolute",inset:-2000,zIndex:90,background:"rgba(2,8,20,.82)",display:"flex",alignItems:"center",justifyContent:"center"},children:W("div",{style:{width:760,borderRadius:22,border:"3px solid #bfefff",background:"radial-gradient(ellipse at 50% 0%,#1d3a66 0%,#0a1428 70%)",boxShadow:"0 0 40px rgba(140,220,255,.5)",padding:"22px 26px",display:"flex",flexDirection:"column",alignItems:"center",gap:16,position:"relative"},children:[
  m("style",{children:"@keyframes wiWob{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg) scale(1.06)}}"}),
  m("button",{onClick:()=>setOpen(!1),style:{position:"absolute",right:14,top:12,width:38,height:38,borderRadius:"50%",border:"1px solid #bfefff",background:"rgba(0,0,0,.5)",color:"#fff",fontSize:18,cursor:"pointer"},children:"×"}),
  m("div",{style:{fontFamily:"Impact, sans-serif",fontSize:32,letterSpacing:"0.04em",color:"#fff",textShadow:"0 0 10px #8fe3ff,0 0 24px #3bb8ff"},children:I.t}),
  m("div",{style:{fontSize:14,color:"#cfefff",textAlign:"center"},children:done||pick!=null?"Morgen gibt es das nächste Geschenk. Frohe Winterpause! ❄️":I.fix?"Heute ist jedes Geschenk gleich voll – such dir eins aus!":"Such dir ein Geschenk aus – in einem steckt vielleicht der Jackpot (15.000 Bits"+(I.x>1?" ×"+I.x:"")+")!"}),
  W("div",{style:{display:"flex",gap:22},children:gifts}),
  m("div",{style:{fontSize:11,color:"rgba(207,239,255,.6)"},children:"Winter-Season bis So 17.01. • alle Minispiele und Dildi City ×2 • Winter-Pass im Menü unter 🎫"})]})})]})}
'''
rep('function LobbyHead(){', GIFT + 'function LobbyHead(){')

# ---------- Winterlook in der Lobby ----------
rep('let sparks=Array.from({length:16},(_,i)=>m("div",{key:i,className:"lbm",style:{position:"absolute",left:(i*83+37)%1280,top:720+(i%5)*20,',
    'let WI=wiOn();let sparks=WI?Array.from({length:34},(_,i)=>m("div",{key:"s"+i,className:"lbm",style:{position:"absolute",left:(i*97+23)%1300-10,top:-30,fontSize:8+(i%5)*4,color:"#fff",opacity:.45+(i%4)*.15,textShadow:"0 0 6px #bfefff",animation:"wiFall "+(8+(i%7)*1.6)+"s linear "+(-i*1.3)+"s infinite"},children:i%3?"❄":"•"})):Array.from({length:16},(_,i)=>m("div",{key:i,className:"lbm",style:{position:"absolute",left:(i*83+37)%1280,top:720+(i%5)*20,')
rep('...sparks]}),   W("div",{key:"neon",style:{marginTop:8,padding:"2px 22px 5px",borderRadius:14,border:"2.5px solid #ff6fc0",animation:"lbBuzz 3s ease-in-out infinite",background:"rgba(20,0,15,.35)",position:"relative"},className:"lbm",children:[    m("div",{className:"lbm",style:{fontFamily:"\'Cinzel Decorative\', serif",fontSize:34,fontWeight:900,letterSpacing:"0.1em",color:"#fff4fb",lineHeight:1.05,textShadow:"0 0 4px #fff,0 0 10px #ff3b9a,0 0 22px #ff3b9a,0 0 42px #ff3b9a,0 0 70px rgba(255,59,154,.6)",animation:"lbNeon 7s linear infinite"},children:"DILDILYNE"}),',
    '...sparks,WI?m("style",{key:"wis",children:"@keyframes wiFall{0%{transform:translate(0,-20px) rotate(0)}50%{transform:translate(30px,380px) rotate(180deg)}100%{transform:translate(-10px,780px) rotate(360deg)}}@keyframes wiBlink{0%,100%{opacity:1}50%{opacity:.25}}"}):null,'
    'WI?W("div",{key:"lights",style:{position:"absolute",left:0,right:0,top:0,height:20},children:Array.from({length:32},(_,i)=>m("div",{key:i,style:{position:"absolute",left:i*40+14,top:4+Math.abs(Math.sin(i*.8))*8,width:9,height:12,borderRadius:"50% 50% 50% 50% / 60% 60% 40% 40%",background:["#ff3b3b","#3bff6a","#ffd24d","#3bb8ff"][i%4],boxShadow:"0 0 10px "+["#ff3b3b","#3bff6a","#ffd24d","#3bb8ff"][i%4],animation:"wiBlink "+(1+(i%3)*.4)+"s ease-in-out "+(i%5)*.3+"s infinite"}}))}):null]}),   W("div",{key:"neon",style:{marginTop:8,padding:"2px 22px 5px",borderRadius:14,border:WI?"2.5px solid #bfefff":"2.5px solid #ff6fc0",animation:"lbBuzz 3s ease-in-out infinite",background:WI?"linear-gradient(180deg,rgba(200,240,255,.22),rgba(10,30,60,.45))":"rgba(20,0,15,.35)",boxShadow:WI?"0 0 18px rgba(150,225,255,.6),inset 0 0 14px rgba(220,248,255,.35)":"none",position:"relative"},className:"lbm",children:[    '
    'WI?m("div",{key:"cap",style:{position:"absolute",left:-6,right:-6,top:-9,height:14,borderRadius:"14px 14px 8px 8px",background:"linear-gradient(180deg,#ffffff,#dff4ff)",boxShadow:"0 2px 6px rgba(0,0,0,.4)"}}):null,'
    'WI?W("div",{key:"ice",style:{position:"absolute",left:14,right:14,bottom:-15,height:15,display:"flex",justifyContent:"space-between",pointerEvents:"none"},children:Array.from({length:14},(_,i)=>m("div",{key:i,style:{width:0,height:0,borderLeft:"4px solid transparent",borderRight:"4px solid transparent",borderTop:(5+(i*7)%10)+"px solid rgba(220,246,255,.9)",filter:"drop-shadow(0 0 3px #9fe8ff)"}}))}):null,'
    'm("div",{className:"lbm",style:{fontFamily:"\'Cinzel Decorative\', serif",fontSize:34,fontWeight:900,letterSpacing:"0.1em",color:WI?"#f2fcff":"#fff4fb",lineHeight:1.05,textShadow:WI?"0 0 4px #fff,0 0 10px #8fe3ff,0 0 22px #3bb8ff,0 0 42px #3bb8ff,0 0 70px rgba(80,180,255,.6)":"0 0 4px #fff,0 0 10px #ff3b9a,0 0 22px #ff3b9a,0 0 42px #ff3b9a,0 0 70px rgba(255,59,154,.6)",animation:"lbNeon 7s linear infinite"},children:"DILDILYNE"}),')
rep('children:"★ CASINO ★ SPIELAUSWAHL ★"})]}),   ]})}',
    'children:WI?"❄ CASINO ★ WINTER-SEASON ❄":"★ CASINO ★ SPIELAUSWAHL ★"})]}),   WI?m(WiGift,{key:"wig"}):null]})}')

open(P, 'w', encoding='utf-8').write(s)
print('ok')
