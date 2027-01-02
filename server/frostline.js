// Frostline: Räume für Freunde. Kommt als drittes Spiel neben Poker und Station Orion auf den Casino-Server.
// Der Browser des Gastgebers rechnet später die Runde samt Bots, der Server verteilt nur Nachrichten.
// Client → Server, alle mit t:'fl':
//   host{name} · join{code,name} · leave · team{v:0|1} · ready{v}
//   Gastgeber: set{map,level} · start · lobby · kick{to} · up{d} (Spielstand an alle) · ev{d} (Ereignis an alle) · pv{to,d}
//   Gast:      in{d} (Eingaben an den Gastgeber)
// Server → Client: welcome · room · err · closed · up · ev · pv · in{from} · gone{id}
const ROOMS = new Map(), TEAM = 5, LETTERS = 'ABCDEFGHJKLMNPQRSTUVWXYZ', MAPS = new Set(['chalet', 'theater', 'zollhaus']), LEVELS = new Set(['leicht', 'normal', 'schwer'])
let next = 1
const clean = (s, n) => String(s ?? '').replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, n)
const send = (ws, o) => { if (ws?.readyState === 1) ws.send(JSON.stringify({ t: 'fl', ...o })) }
const cast = (r, o, but) => { const s = JSON.stringify({ t: 'fl', ...o }); for (const m of r.members.values()) if (m.ws !== but && m.ws.readyState === 1) m.ws.send(s) }
const count = (r, v) => [...r.members.values()].filter(m => m.team === v).length
const tell = r => cast(r, { a: 'room', code: r.code, host: r.host.id, map: r.map, level: r.level, started: r.started, list: [...r.members.values()].map(({ id, name, team, ready }) => ({ id, name, team, ready })) })
function code() { for (;;) { let c = ''; for (let i = 0; i < 4; i++) c += LETTERS[Math.random() * LETTERS.length | 0]; if (!ROOMS.has(c)) return c } }
const fits = d => d && typeof d === 'object' && JSON.stringify(d).length <= 7000

export function frostlineLeave(ws, why) {
  const me = ws._fl; if (!me) return
  ws._fl = null; const r = me.room; r.members.delete(me.id)
  if (why) send(ws, { a: 'closed', m: why })
  if (r.host === me) { cast(r, { a: 'closed', m: 'Der Gastgeber hat den Raum geschlossen.' }); for (const m of r.members.values()) m.ws._fl = null; ROOMS.delete(r.code); return }
  send(r.host.ws, { a: 'gone', id: me.id }); tell(r)
}
export function onFrostline(ws, m) {
  if (m.a === 'host' || m.a === 'join') {
    const name = clean(m.name, 14); let r
    if (!name) return send(ws, { a: 'err', m: 'Melde dich zuerst an.' })
    if (m.a === 'join') {
      r = ROOMS.get(clean(m.code, 4).toUpperCase())
      if (!r) return send(ws, { a: 'err', m: 'Diesen Raum gibt es nicht. Stimmt der Code?' })
      if (r.started) return send(ws, { a: 'err', m: 'Das Match läuft schon.' })
      if (r.members.size >= TEAM * 2) return send(ws, { a: 'err', m: 'Der Raum ist voll. Es passen 10 Spieler hinein.' })
      if ([...r.members.values()].some(p => p.ws !== ws && p.name.toLowerCase() === name.toLowerCase())) return send(ws, { a: 'err', m: 'Dieser Name ist schon im Raum.' })
    }
    frostlineLeave(ws)
    if (m.a === 'join' && !ROOMS.has(r.code)) return send(ws, { a: 'err', m: 'Diesen Raum gibt es nicht mehr.' })
    if (!r) { r = { code: code(), members: new Map(), host: null, started: false, map: 'chalet', level: 'normal' }; ROOMS.set(r.code, r) }
    const me = { id: 'f' + next++, ws, name, room: r, ready: false, team: count(r, 0) <= count(r, 1) ? 0 : 1 }
    r.members.set(me.id, me); r.host ??= me; ws._fl = me
    send(ws, { a: 'welcome', id: me.id, code: r.code }); return tell(r)
  }
  const me = ws._fl; if (!me) return
  const r = me.room
  if (m.a === 'leave') return frostlineLeave(ws)
  if (m.a === 'team' && !r.started) { const v = m.v ? 1 : 0; if (v === me.team) return; if (count(r, v) >= TEAM) return send(ws, { a: 'err', m: 'Dieses Team ist voll.' }); me.team = v; me.ready = false; return tell(r) }
  if (m.a === 'ready' && !r.started) { me.ready = !!m.v; return tell(r) }
  if (r.host !== me) { if (m.a === 'in' && r.started && fits(m.d)) send(r.host.ws, { a: 'in', from: me.id, d: m.d }); return }
  if (m.a === 'set' && !r.started) { if (MAPS.has(m.map)) r.map = m.map; if (LEVELS.has(m.level)) r.level = m.level; return tell(r) }
  if (m.a === 'kick') { const p = r.members.get(clean(m.to, 12)); if (p && p !== me) frostlineLeave(p.ws, 'Der Gastgeber hat dich entfernt.'); return }
  if (m.a === 'start' && !r.started) {
    if ([...r.members.values()].some(p => p !== me && !p.ready)) return send(ws, { a: 'err', m: 'Es sind noch nicht alle bereit.' })
    r.started = true; return tell(r)
  }
  if (m.a === 'lobby') { r.started = false; for (const p of r.members.values()) p.ready = false; return tell(r) }
  if (!r.started || !fits(m.d)) return
  if (m.a === 'up' || m.a === 'ev') return cast(r, { a: m.a, d: m.d }, ws)
  if (m.a === 'pv') send(r.members.get(clean(m.to, 12))?.ws, { a: 'pv', d: m.d })
}
export const frostlineStatus = () => ROOMS.size
