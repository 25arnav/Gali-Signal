/* Shared state for the board (index.html) and the admin portal (admin.html).
   Prototype only: uses localStorage. Production would use Firebase/Supabase. */
var GS = {
  KEY: 'gali_signal_state_v1',
  def: function () {
    var n = Date.now();
    return {
      lanes: [
        { id: 3, name: 'GALI 3', dir: '→', total: 8, free: 6, mode: 'auto', cam: true, t: n },
        { id: 5, name: 'GALI 5', dir: '→', total: 6, free: 0, mode: 'auto', cam: true, t: n },
        { id: 7, name: 'GALI 7', dir: '←', total: 5, free: 2, mode: 'auto', cam: true, t: n }
      ],
      nextLot: 'LOT 2, 400 m →',
      fallback: 'P → FREE PARKING 50 m',
      sponsors: ['Sharma Electronics', 'Cotton Gali Traders'],
      audit: { right: 0, checks: 0 },
      staleMin: 3
    };
  },
  load: function () {
    try { var s = localStorage.getItem(this.KEY); if (s) return JSON.parse(s); } catch (e) {}
    return this.def();
  },
  save: function (s) { try { localStorage.setItem(this.KEY, JSON.stringify(s)); } catch (e) {} },
  reset: function () { try { localStorage.removeItem(this.KEY); } catch (e) {} },
  /* What the board shows for one lane. Never shows a number it cannot trust. */
  view: function (l, s) {
    var stale = (Date.now() - l.t) > s.staleMin * 60000;
    if (l.mode === 'closed') return { txt: 'CLOSED', cls: 'x', hard: true };
    if (l.mode === 'full') return { txt: 'FULL', cls: 'x', hard: true };
    if (l.mode === 'maint' || !l.cam || stale) return { txt: 'P ' + l.dir + ' 50 m', cls: 'a', hard: false };
    return l.free > 0 ? { txt: l.free + ' FREE', cls: 'f', hard: false } : { txt: 'FULL', cls: 'x', hard: true };
  },
  ago: function (t) {
    var m = Math.floor((Date.now() - t) / 60000);
    return m < 1 ? 'just now' : m + ' min ago';
  }
};
