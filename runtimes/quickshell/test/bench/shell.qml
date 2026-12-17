// What bench.sh runs, in a copy of the runtime: each widget of BENCH_FILES in a window, its sources off, so no
// command or request of its own runs. A line "ROW {...}" each, and a picture in BENCH_OUT as it stands at a
// fixed time.

import QtQuick
import Quickshell
import "." as O
import "Owl.js" as Owl

ShellRoot {
  id: sh
  property var files: (Quickshell.env("BENCH_FILES") || "").split("\n").filter(function(x) { return x })
  readonly property string out: Quickshell.env("BENCH_OUT")
  readonly property int frames: 40
  property int at: 0
  property int n: 0
  property real t0: 0
  property var w: null
  property var o: null
  property var row: null
  property var pal: Owl.themeFromToml("")

  O.OwlHost { id: host; stateDir: sh.out + "/state" }
  Component { id: widgetC; O.OwlWidget { host: host; palette: sh.pal; active: false; width: 396; height: 264; dp: 1 } }
  Component { id: nodeC; O.OwlNode { width: 396; height: 264 } }
  FloatingWindow {
    implicitWidth: 396
    implicitHeight: 264
    Rectangle { id: stage; anchors.fill: parent; color: "#1a1b26" }
  }

  Timer { interval: 400; running: true; onTriggered: sh.open() }
  Timer { id: opened; interval: 60; onTriggered: sh.build() }
  Timer { id: settled; interval: 400; onTriggered: sh.shoot() }
  Timer { id: tick; interval: 1; repeat: true; onTriggered: sh.step() }

  function canvases(it, out) {
    if (it.drawsTime !== undefined && it.opsKey !== undefined) out.push(it)
    for (var i = 0; i < it.children.length; i++) canvases(it.children[i], out)
    return out
  }

  function open() {
    if (at >= files.length) { Qt.quit(); return }
    w = widgetC.createObject(stage, { path: files[at] })
    opened.start()
  }

  function build() {
    row = { file: files[at] }
    if (!w.tree) { row.error = String(w.error).split("\n")[0]; return next() }
    var t = Date.now()
    Owl.compile(w.sourceText, "en")
    row.compile = Date.now() - t
    var c = w.tree.children
    t = Date.now()
    o = nodeC.createObject(stage, { widget: w, node: c.length === 1 ? c[0] : { kind: "Column", p: { gap: 0 }, h: {}, a: {}, c: c } })
    row.create = Date.now() - t
    if (!w.program.animated) return settled.start()
    n = 0
    tick.start()
  }

  // As OwlWidget's clock does it, at times that are the same each run.
  function step() {
    if (n === 5) { Owl.BENCH.draws = 0; Owl.BENCH.ms = 0; t0 = Date.now() }
    if (n === 5 + frames) {
      tick.stop()
      row.frame = (Date.now() - t0) / frames
      row.draw = Owl.BENCH.ms / frames
      row.draws = Owl.BENCH.draws / frames
      return settled.start()
    }
    if (w.step) {
      w.clockStart = 0
      w.step(1000 + n * 33)
    } else {
      if (w.hasFrame) w.instance.stepFrame(n === 0 ? 0 : 0.033)
      w.instance.frame(1 + n * 0.033)
      w.frame++
      if (w.tree.readsTime) w.render()
    }
    n++
  }

  function shoot() {
    var all = canvases(o, [])
    var timed = all.filter(function(c) { return c.drawsTime }).length
    row.canvases = all.length
    // A Popup's canvases are in a window of their own, which this doesn't reach.
    row.miscounted = !/\bPopup\b/.test(w.sourceText) && timed !== w.timeCanvases
    row.frozen = timed > 0 && !w.needsFrames
    stage.grabToImage(function(r) {
      r.saveToFile(sh.out + "/" + sh.at + ".png")
      sh.next()
    })
  }

  function next() {
    console.log("ROW " + JSON.stringify(row))
    if (o) o.destroy()
    w.destroy()
    o = null
    at++
    Qt.callLater(open)
  }
}
