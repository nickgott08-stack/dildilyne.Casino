"""Winter-Fix (16.12.2026): Wer nach Mitternacht noch mit der alten Version gespielt hat, dem hat der alte Code Pass 1
auf „Pass 2, 0 XP“ zurückgesetzt (betraf Nick). Im Winter wird das einmal repariert: Stufen bis zur höchsten
Kosmetik, die man besitzt, gelten als abgeholt, XP = eine Stufe mehr (die ist dann gratis abholbar)."""
import sys
P = 'dildilyne_casino_koop.html'
s = open(P, encoding='utf-8').read()
if 'fixPs2' in s:
    print('schon drin'); sys.exit()
a = 'if(u&&DD.s.ss1&&!DD.s.fixPsn1){'
if s.count(a) != 1: sys.exit('Stelle nicht gefunden')
fix = ('if(u&&wiOn()&&DD.s.ps&&DD.s.ps.p===1&&!DD.s.fixPs2){try{let own=(DD.s.cos||{}).own||{},T=psTrack1(),hl=0;'
       'T.forEach((r,i)=>{if(r.k!=="bits"&&r.k!=="pack"&&own[r.id])hl=i+1});let rc={};for(let l=1;l<=hl;l++)rc[l]=1;'
       'DD.s.ps={p:0,xp:Math.min(PS_MAX,hl+1)*PS_XP,rc,d:{id:""},w:{id:""},dc:{},wc:{}};DD.s.fixPs2=1;DD.save()}catch(e){}}')
s = s.replace(a, fix + a)
open(P, 'w', encoding='utf-8').write(s)
print('ok')
