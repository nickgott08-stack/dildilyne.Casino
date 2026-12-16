// Station Orion – Online-Räume für Freunde.
// Der Browser des Hosts rechnet das ganze Spiel (inkl. Bots); der Server verteilt nur Nachrichten im Raum.
// Client → Server (alle mit t:'or'):
//   {a:'host', name, color}            Raum erstellen (4-stelliger Code)
//   {a:'join', code, name, color}      Raum beitreten
//   {a:'leave'}                        Raum verlassen
//   Host:  {a:'start'} · {a:'lobby'} · {a:'up', d} (Zustand an alle) · {a:'ev', d} (Ereignis an alle) · {a:'pv', to, d} (privat)
//   Gast:  {a:'in', d}                 Eingabe/Aktion an den Host
// Server → Client: welcome · lobby · err · up · ev · pv · in (nur Host, mit from) · gone (nur Host) · closed

const ROOMS = new Map();
const MAX = 10;
let nid = 1;
const clean = (s, n) => String(s == null ? '' : s).replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, n);
const COLOR = /^#[0-9a-fA-F]{6}$/;
const LETTERS = 'ABCDEFGHJKLMNPQRSTUVWXYZ';

function newCode() {
  for (let k = 0; k < 200; k++) {
    let c = '';
    for (let i = 0; i < 4; i++) c += LETTERS[Math.floor(Math.random() * LETTERS.length)];
    if (!ROOMS.has(c)) return c;
  }
  return 'X' + Date.now().toString(36).slice(-3).toUpperCase();
}
function send(ws, o) {
  if (ws && ws.readyState === 1) ws.send(JSON.stringify(o));
}
function cast(r, o, except) {
  const s = JSON.stringify(o);
  for (const m of r.members.values()) if (m.ws !== except && m.ws.readyState === 1) m.ws.send(s);
}
function lobby(r) {
  cast(r, { t: 'or', a: 'lobby', code: r.code, host: r.host.id, started: r.started, list: [...r.members.values()].map((m) => ({ id: m.id, name: m.name, color: m.color })) });
}
function payload(d) {
  if (!d || typeof d !== 'object') return null;
  const s = JSON.stringify(d);
  return s.length > 7000 ? null : d;
}

export function orionLeave(ws) {
  const me = ws._or;
  if (!me) return;
  ws._or = null;
  const r = me.room;
  r.members.delete(me.id);
  if (r.host === me) {
    cast(r, { t: 'or', a: 'closed', m: 'Der Host hat den Raum verlassen.' });
    for (const m of r.members.values()) m.ws._or = null;
    ROOMS.delete(r.code);
    return;
  }
  send(r.host.ws, { t: 'or', a: 'gone', id: me.id, name: me.name });
  if (!r.members.size) ROOMS.delete(r.code);
  else lobby(r);
}

export function onOrion(ws, m) {
  const me = ws._or;
  if (m.a === 'host' || m.a === 'join') {
    orionLeave(ws);
    const name = clean(m.name, 16) || 'Gast',
      color = COLOR.test(m.color) ? m.color : '#46d8cb';
    let r;
    if (m.a === 'host') {
      r = { code: newCode(), members: new Map(), host: null, started: false };
      ROOMS.set(r.code, r);
    } else {
      r = ROOMS.get(clean(m.code, 6).toUpperCase());
      if (!r) return send(ws, { t: 'or', a: 'err', m: 'Diesen Raum gibt es nicht. Code richtig?' });
      if (r.started) return send(ws, { t: 'or', a: 'err', m: 'Die Runde läuft schon. Warte, bis sie vorbei ist.' });
      if (r.members.size >= MAX) return send(ws, { t: 'or', a: 'err', m: 'Der Raum ist voll (10 Spieler).' });
    }
    const p = { id: 'o' + nid++, ws, name, color, room: r };
    r.members.set(p.id, p);
    if (!r.host) r.host = p;
    ws._or = p;
    send(ws, { t: 'or', a: 'welcome', id: p.id, code: r.code, host: r.host === p });
    lobby(r);
    return;
  }
  if (!me) return;
  const r = me.room,
    isHost = r.host === me;
  if (m.a === 'leave') return orionLeave(ws);
  if (isHost) {
    if (m.a === 'start') {
      r.started = true;
      return lobby(r);
    }
    if (m.a === 'lobby') {
      r.started = false;
      return lobby(r);
    }
    const d = payload(m.d);
    if (!d) return;
    if (m.a === 'up' || m.a === 'ev') return cast(r, { t: 'or', a: m.a, d }, ws);
    if (m.a === 'pv') {
      const to = r.members.get(clean(m.to, 12));
      if (to) send(to.ws, { t: 'or', a: 'pv', d });
    }
    return;
  }
  if (m.a === 'in') {
    const d = payload(m.d);
    if (d) send(r.host.ws, { t: 'or', a: 'in', from: me.id, d });
  }
}

export function orionStatus() {
  return ROOMS.size;
}
