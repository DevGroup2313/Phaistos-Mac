"""heads_build.py : the heads of Mentes, Concordia, the Guide and Settings put into Phaistos's page (3.87), called by make_phaistos.py.

Each head stands before its city (Babylon, the Roman Forum, Alexandria, Athens: planes/, page/*.json), looked along, come nearer and opened
over the whole window (page/pool_cities.py, page/city_ui.js, page/cities.css); its keys are folded into one key in the head's top right corner,
and beside it in the same well the key of the head's instrument: three of Phaistos's own for each head, drawn live (instruments/). The words
stand over the city with no haze behind them (the owner's words of 26 December 2026: "I do however hate the white or light greyish shading").
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CITIES = (("summit", "babylon"), ("ridge2", "rome"), ("sea", "pharos"), ("ridge", "athens"))


def heads_into(s, pool_js, log=print):
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "pool_new.js")
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "page", "pool_cities.py"), pool_js, out], capture_output=True, text=True)
        if r.returncode:
            sys.exit("heads_build: pool_cities.py stopped: " + (r.stderr or r.stdout)[-400:])
        new = open(out, encoding="utf-8").read().strip()
    sys.path.insert(0, os.path.join(HERE, "page"))
    import build_trial   # noqa: E402  (its apply(): the heads, the corner keys, the instruments, into the page)
    args = ["%s=%s:%s" % (k, os.path.join(HERE, "planes", c), os.path.join(HERE, "page", c + ".json")) for k, c in CITIES]
    s, cities = build_trial.apply(s, new, args, log)
    log("  the heads: their cities (%s), the corner keys, twelve instruments of Phaistos's own"
        % ", ".join("%s %d KB" % (c["id"], sum(len(v) for v in c["planes"].values()) // 1024) for c in cities.values()))
    return s
