/* ============ PHAISTOS · NO PURPLE, EVEN IN WHAT IS DRAWN AS THE APP RUNS (28 November 2026) ============
   Her words: "I don't want to see any purple inside of Phaistos, please take this seriously!" make_phaistos.py moves every colour the
   page writes off purple (no_purple.py). A few colours are only made while the app runs: a wheel or a sound drawn on a canvas, a colour
   worked out from a number. Every colour given to a canvas passes here first, and a purple one leaves in Phaistos's warm palette, by the
   same rule as the build's: a strong purple to the palette's stop of its lightness, a greyish lilac to a warm grey of its lightness. */
(function (W) {
  "use strict";
  var STOPS = /*PHX_STOPS*/[];   /* the palette's colour for each lightness, 0 to 100, from make_phaistos.py */
  var NAMES = { purple: [128, 0, 128], violet: [238, 130, 238], indigo: [75, 0, 130], orchid: [218, 112, 214], plum: [221, 160, 221],
    magenta: [255, 0, 255], fuchsia: [255, 0, 255], lavender: [230, 230, 250], thistle: [216, 191, 216], mediumpurple: [147, 112, 219],
    blueviolet: [138, 43, 226], darkviolet: [148, 0, 211], darkorchid: [153, 50, 204], mediumorchid: [186, 85, 211], rebeccapurple: [102, 51, 153],
    darkmagenta: [139, 0, 139], slateblue: [106, 90, 205], darkslateblue: [72, 61, 139], mediumslateblue: [123, 104, 238] };
  function hls(r, g, b) {
    r /= 255; g /= 255; b /= 255;
    var mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, c = mx - mn, h = 0, s = 0;
    if (c > 1e-9) {
      s = l > 0.5 ? c / (2 - mx - mn) : c / (mx + mn);
      h = mx === r ? ((g - b) / c) % 6 : mx === g ? (b - r) / c + 2 : (r - g) / c + 4; h *= 60; if (h < 0) h += 360;
    }
    return [h, l, s];
  }
  function fromHls(h, l, s) {
    var c = (1 - Math.abs(2 * l - 1)) * s, x = c * (1 - Math.abs((h / 60) % 2 - 1)), m = l - c / 2, r = 0, g = 0, b = 0;
    if (h < 60) { r = c; g = x; } else if (h < 120) { r = x; g = c; } else if (h < 180) { g = c; b = x; }
    else if (h < 240) { g = x; b = c; } else if (h < 300) { r = x; b = c; } else { r = c; b = x; }
    return [Math.round((r + m) * 255), Math.round((g + m) * 255), Math.round((b + m) * 255)];
  }
  function warm(r, g, b) {
    var c = Math.max(r, g, b) - Math.min(r, g, b); if (c < 6) return null;
    var x = hls(r, g, b); if (x[0] < 230 || x[0] > 332) return null;
    if (c >= 48 && x[2] > 0.25 && STOPS.length === 101) { var h = STOPS[Math.max(0, Math.min(100, Math.round(x[1] * 100)))]; return [parseInt(h.substr(1, 2), 16), parseInt(h.substr(3, 2), 16), parseInt(h.substr(5, 2), 16)]; }
    return fromHls(32, x[1], Math.min(x[2], 0.12) * 0.45 * Math.max(0, Math.min(1, (x[1] - 0.55) / 0.35)));   /* dark: no hue at all */
  }
  function parse(v) {
    var t = v.trim().toLowerCase(), m;
    if ((m = /^#([0-9a-f]{3,8})$/.exec(t))) {
      var h = m[1]; if (h.length === 5 || h.length === 7) return null;
      if (h.length < 5) h = h.replace(/./g, function (ch) { return ch + ch; });
      return [parseInt(h.substr(0, 2), 16), parseInt(h.substr(2, 2), 16), parseInt(h.substr(4, 2), 16), h.length === 8 ? parseInt(h.substr(6, 2), 16) / 255 : 1];
    }
    if ((m = /^rgba?\(\s*([\d.]+)(?:\s*,\s*|\s+)([\d.]+)(?:\s*,\s*|\s+)([\d.]+)(?:\s*[,\/]\s*([\d.]+)(%?))?\s*\)$/.exec(t)))
      return [+m[1], +m[2], +m[3], m[4] == null ? 1 : (m[5] ? +m[4] / 100 : +m[4])];
    if ((m = /^hsla?\(\s*(-?[\d.]+)(?:deg)?(?:\s*,\s*|\s+)([\d.]+)%(?:\s*,\s*|\s+)([\d.]+)%(?:\s*[,\/]\s*([\d.]+)(%?))?\s*\)$/.exec(t))) {
      var q = fromHls(((+m[1] % 360) + 360) % 360, +m[3] / 100, +m[2] / 100);
      return [q[0], q[1], q[2], m[4] == null ? 1 : (m[5] ? +m[4] / 100 : +m[4])];
    }
    if (NAMES[t]) return NAMES[t].concat([1]);
    return null;
  }
  function fix(v) {
    if (typeof v !== "string" || v.length > 64) return v;
    var p = parse(v); if (!p) return v;
    var n = warm(p[0], p[1], p[2]); if (!n) return v;
    return p[3] >= 1 ? "rgb(" + n.join(",") + ")" : "rgba(" + n.join(",") + "," + p[3] + ")";
  }
  function wrap(proto, key) {
    try {
      var d = Object.getOwnPropertyDescriptor(proto, key); if (!d || !d.set) return;
      Object.defineProperty(proto, key, { configurable: true, enumerable: d.enumerable, get: d.get, set: function (v) { d.set.call(this, fix(v)); } });
    } catch (e) {}
  }
  try {
    [W.CanvasRenderingContext2D, W.OffscreenCanvasRenderingContext2D].forEach(function (C) {
      if (!C) return; ["fillStyle", "strokeStyle", "shadowColor"].forEach(function (k) { wrap(C.prototype, k); });
    });
    if (W.CanvasGradient) { var add = W.CanvasGradient.prototype.addColorStop; W.CanvasGradient.prototype.addColorStop = function (o, c) { return add.call(this, o, fix(c)); }; }
  } catch (e) {}
  W.__phxWarm = fix;
})(window);
