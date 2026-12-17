// Holds what Owl.js keeps between changes to what it would work out afresh.
//
// An Instance works a `let` out again only when something it was made from
// changed. run.sh can't see one left stale: it asks each widget once. So this
// runs two instances of every file side by side through the same made-up
// sources, states, taps, triggers, frames, resizes, palettes and clock -- one
// as it is, the other told to forget every let at each change -- and after
// each step both must give the same tree, drawings, states and calls.
//
//   node replay.js <Owl.js> [--steps n] [--seed n] <widget.owl>...
//
// It also prints how many lets each worked out: the kept ones are the gain.
const fs = require('fs'), path = require('path'), Module = require('module')
const args = process.argv.slice(2)
const opt = (name, def) => { const i = args.indexOf(name); return i < 0 ? def : Number(args.splice(i, 2)[1]) }
const steps = opt('--steps', 30), seed0 = opt('--seed', 1)
const file = path.resolve(args.shift())
const m = new Module(file)
m.filename = file
m._compile(fs.readFileSync(file, 'utf8').replace(/^\.pragma library/, '//'), file)
const Owl = m.exports
Owl.setWeekStart(0)

const realNow = Date.now
let wall = Date.UTC(2026, 0, 31, 22, 50)
Date.now = () => wall

function rng(seed) { return () => { seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 } }

const theme = JSON.parse(fs.readFileSync(path.join(__dirname, 'base.fixture.json'), 'utf8')).theme

// Objects with Maps in them, functions left out, as text to compare.
const seen = v => JSON.stringify(v, (k, x) => x instanceof Map ? { map: [...x] } : typeof x === 'function' ? 'fn' : x === undefined ? null
  : typeof x === 'number' && !isFinite(x) ? String(x) : x && x.constructor && x.constructor.name === 'Mesh' ? 'mesh' : x)

function make(program, world, fresh) {
  const log = []
  const s = { log, lets: 0, readings: 0 }
  const host = {
    theme: n => world.theme[n] === undefined ? null : world.theme[n] >>> 0,
    tile: n => world.tile[n] === undefined ? null : world.tile[n],
    act: (n, a) => log.push(['act', n, a]), runInto: (c, k) => log.push(['run', c, k]),
    post: (...a) => log.push(['post', ...a]), report: t => log.push(['report', t]), changed() {}
  }
  const inst = s.inst = new Owl.Instance(program, host, {})
  // A step limit counts work, and the two do different amounts of it.
  inst.budget.limit = inst.drawBudget.limit = 3e6
  if (fresh) inst.invalidateSlot = inst.look = function() { this.looked = true; this.invalidate() }
  const cache = inst.letCache
  inst.letCache = new Proxy(cache, { set(t, k, v) { if (v !== undefined && k !== 'length') s.lets++; t[k] = v; return true } })
  return s
}

function canvases(nodes, out) { for (const n of nodes) { if (n.draw) out.push(n); canvases(n.c, out) } return out }
function handlers(nodes, out) { for (const n of nodes) { for (const h in n.h) out.push(n.h[h]); handlers(n.c, out) } return out }

// A value of a source's kind, made of the names the file reads fields by.
function made(r, names, depth) {
  const k = r()
  if (depth > 0 && k < 0.45) { const o = new Map(); for (const n of names) if (r() < 0.7) o.set(n, made(r, names, depth - 1)); return o }
  if (depth > 0 && k < 0.65) return Array.from({ length: Math.floor(r() * 5) }, () => made(r, names, depth - 1))
  if (k < 0.8) return Math.floor(r() * 200) - 20
  if (k < 0.9) return ['ok', '07:30', '2026-02-01', 'a b\nc d', '12', ''][Math.floor(r() * 6)]
  return k < 0.95 ? r() < 0.5 : null
}
// Another value like the one a state has.
function like(v, r) {
  if (typeof v === 'number') return r() < 0.5 ? v + 1 : Math.floor(r() * 20)
  if (typeof v === 'boolean') return !v
  if (typeof v === 'string') return r() < 0.5 ? v + 'x' : ''
  if (Array.isArray(v)) return v.length && r() < 0.5 ? v.slice(1) : v.concat(v.slice(0, 1))
  return v
}

let failed = 0, done = 0, skipped = 0
const sum = { kept: 0, fresh: 0 }
for (const f of args) {
  const src = fs.readFileSync(f, 'utf8')
  let program
  try { program = Owl.compile(src, 'en') } catch (e) { skipped++; continue }
  const name = path.basename(path.dirname(f)) + '/' + path.basename(f)
  const r = rng(seed0)
  const world = { theme: Object.assign({}, theme), tile: { cols: 4, rows: 3, tileWidth: 300, tileHeight: 220, screenWidth: 400, screenHeight: 860,
    screenInset: 0, screenTop: 0, screenLeft: 0, screenRight: 0, corners: 0, screenRadius: 0, gapsIn: 5, gapsOut: 10, borderWidth: 2, tileOpacity: 1, tileFrost: 0, linux: true } }
  const names = [...new Set([...src.slice(0, 200000).matchAll(/\.([a-zA-Z_]\w*)/g)].map(x => x[1]))].slice(0, 40)
  let time = 1, pair, what = 'start'
  // The same on both, with the same luck. What each gives, or throws, is compared below.
  const both = g => { const s = Math.floor(r() * 1e9); return pair.map(p => { Math.random = rng(s); try { return g(p.inst, p) } catch (e) { return 'threw ' + e.message } }) }
  const start = Math.floor(r() * 1e9)
  pair = [false, true].map(fresh => { Math.random = rng(start); return make(program, world, fresh) })
  const look = () => {
    const out = both((inst, p) => {
      const t = inst.render(false)
      p.tree = t
      const s = program.screen ? inst.render(true) : null
      p.nodes = t.children.concat(s ? s.children : [])
      return seen([t, s, inst.frameRate(), canvases(p.nodes, []).map(n => n.draw(280, 200)), inst.values, inst.sampled, inst.readsTime,
        [...new Set(inst.renderReads)].sort(), inst.sources().map(x => [x.arg(), x.headers()])])
    })
    const logs = pair.map(p => seen(p.log.splice(0)))
    if (out[0] === out[1] && logs[0] === logs[1]) return true
    const [a, b] = out[0] === out[1] ? logs : out
    let i = 0
    while (a[i] === b[i]) i++
    console.log('not ok - ' + name + ' after ' + what + '\n  kept:  ' + a.slice(Math.max(0, i - 80), i + 80) + '\n  fresh: ' + b.slice(Math.max(0, i - 80), i + 80))
    return false
  }
  const slots = t => program.globals.map((g, i) => g.type === t ? i : -1).filter(i => i >= 0)
  const sources = slots('source'), states = slots('state')
  const begun = realNow()
  let ok = look()
  for (let i = 0; i < steps && ok && realNow() - begun < 4000; i++) {
    const k = r()
    if (sources.length && k < 0.3) {
      const s = sources[Math.floor(r() * sources.length)], g = program.globals[s]
      const v = g.kind === 'clock' ? wall / 1000 : g.kind.startsWith('android') || g.json || g.status ? made(r, names, 3) : ['12\n7\n30', 'up 3 days', '', '42', '{"a": 1}'][Math.floor(r() * 5)]
      what = 'source ' + g.name
      both(inst => inst.setSource(s, v))
    } else if (states.length && k < 0.5) {
      const s = states[Math.floor(r() * states.length)]
      what = 'state ' + program.globals[s].name
      const v = like(pair[0].inst.values[s], r)
      both(inst => inst.setState(s, v))
    } else if (k < 0.65) {
      what = 'a handler'
      const n = Math.floor(r() * 1e6), a = [r() * 280, r() * 200, r() * 10]
      both((inst, p) => { const hs = handlers(p.nodes, []); if (hs.length) hs[n % hs.length](...a) })
    } else if (k < 0.8) {
      what = 'a frame'
      time += 0.033
      both(inst => { if (inst.hasFrame()) inst.stepFrame(0.033); inst.frame(time) })
    } else if (k < 0.88 && program.triggers.length) {
      const t = program.triggers.findIndex(x => x.kind === 'every')
      what = 'a trigger'
      both(inst => { if (t >= 0) inst.fire(t); inst.tick(wall / 1000) })
    } else if (k < 0.93) {
      // The host resizes a tile with invalidate(); what it names without one comes with the next change.
      what = 'a resize'
      world.tile.tileWidth += 10
      both(inst => inst.invalidate())
    } else if (k < 0.96) {
      what = 'a palette'
      world.theme.accent = world.theme.accent === theme.accent ? theme.red : theme.accent
      both(inst => inst.invalidate())
    } else {
      what = 'another cell and a later clock'
      world.tile.cols = world.tile.cols === 4 ? 5 : 4
      wall += 3600e3 * 5
      // As any write does, whatever it wrote.
      both(inst => inst.invalidateSlot(-1))
    }
    ok = look()
  }
  done++
  if (!ok) failed++
  sum.kept += pair[0].lets
  sum.fresh += pair[1].lets
}
console.log((failed || !done ? 'not ok' : 'ok') + ' - ' + (done - failed) + ' of ' + done + ' files give the same with lets kept as without'
  + (skipped ? ', ' + skipped + " don't compile here" : '') + '; lets worked out: ' + sum.kept + ' against ' + sum.fresh)
process.exit(failed || !done ? 1 : 0)
