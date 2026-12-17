// What one frame of a Canvas may cost in triangles, all its scenes together: a limit a scene would let a
// widget draw a big mesh in a hundred of them.
//
//   node limits.js <Owl.js>
const fs = require('fs'), path = require('path'), Module = require('module')
const file = path.resolve(process.argv[2])
const m = new Module(file)
m.filename = file
m._compile(fs.readFileSync(file, 'utf8').replace(/^\.pragma library/, '//'), file)
const Owl = m.exports

let failed = 0
// plane(128) is 32768 triangles; looked at from above, its back is turned away.
function frame(name, scenes, model, shown, problem) {
  const problems = []
  const program = Owl.compile('widget "limits" { meta { owl: 22 } let m = plane(128) Canvas { for i in range(' + scenes
    + ') { scene({eye: [0, 0, 3], look: [0, 0, 0]}) { ' + model + ' } } } }')
  const inst = new Owl.Instance(program, { theme: () => null, tile: () => null, act() {}, runInto() {}, changed() {}, report: s => problems.push(s) }, {})
  const node = inst.render(false).children[0]
  // Twice: each frame starts anew.
  for (let i = 0; i < 2; i++) {
    problems.length = 0
    const got = node.draw(300, 200).reduce((n, op) => n + op.cols.length, 0)
    const ok = got === shown && (problem === null ? problems.length === 0 : problems.length === 1 && problems[0].includes(problem))
    if (!ok) failed = 1
    console.log((ok ? 'ok' : 'not ok') + ' - ' + name + (ok ? '' : ': ' + got + ' triangles, ' + JSON.stringify(problems)))
  }
}
const facing = 'model(m, turn: [90, 0, 0], twoSided: true)', away = 'model(m, turn: [-90, 0, 0])'
frame('one scene of a big mesh', 1, facing, 32768, null)
frame('scenes share what a frame shows', 100, facing, 32768, 'more than 60000 triangles in one frame')
frame('models turned away, a few', 7, away, 0, null)
frame('models turned away count too', 100, away, 0, 'models of more than 240000 triangles in one frame')
process.exit(failed)
