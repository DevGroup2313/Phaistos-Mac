"""Writes Phaistos 4.14 into each of its four repositories' changed files (1 January 2027).

usage: python3 release414.py <OUT_DIR of phaistos414.py> <STAGE>
STAGE holds one folder per repository (mac, windows, fire, ios), each with the files below as they are at 4.13, at their paths in
that repository. Each version line is found exactly once, or nothing is written. The page goes into each as phaistos.html (the Master
edition, from which each build makes Phaistos Full with tools/make_full.py), and the elven valley's land beside it as
carried-ing-quiet-place-vale.txt, the file whose length and fingerprint the page names. The other files carried beside the page and the
computer app do not change in 4.14."""
import os, shutil, sys

PREV, VER = "4.13", "4.14"
LINES = {
    "mac": [(".github/workflows/build-mac.yml", 'V="{v}.$(date -u +%Y%m%d).${{{{ github.run_number }}}}"'),
            ("phaistos.spec", "APP_VERSION = os.environ.get('INGENIUM_VERSION', '{v}')")],
    "windows": [(".github/workflows/build-windows.yml", 'echo "INGENIUM_VERSION={v}.$(date -u +%Y%m%d).${{{{ github.run_number }}}}" >> "$GITHUB_ENV"')],
    "fire": [(".github/workflows/build-android.yml", 'echo "INGENIUM_BUILD={v}.$(date -u +%Y%m%d).${{{{ github.run_number }}}}" >> "$GITHUB_ENV"'),
             ("phaistos_android_project/app/build.gradle", 'versionName (System.getenv(\'INGENIUM_BUILD\') ?: "{v}.${{buildDay}}.${{runNumber}}")')],
    "ios": [(".github/workflows/build-ios.yml", 'echo "INGENIUM_BUILD={v}.$(date -u +%Y%m%d).${{{{ github.run_number }}}}" >> "$GITHUB_ENV"'),
            ("phaistos_ios_project/project.yml", 'MARKETING_VERSION: "{v}"')],
}


def main(out_dir, stage):
    page = os.path.join(out_dir, "phaistos.html")
    side = os.path.join(out_dir, "carried-ing-quiet-place-vale.txt")
    pg = open(page, encoding="utf-8").read()
    import hashlib
    raw = open(side, "rb").read()
    if 'data-side-sha256="%s" data-defer-bytes="%d"' % (hashlib.sha256(raw).hexdigest(), len(raw)) not in pg:
        raise SystemExit("the valley beside the page is not the file the page names")
    if '<meta name="phaistos-build" content="%s">' % VER not in pg[:1200000]:
        raise SystemExit("the page given is not Phaistos " + VER)
    todo = []
    for repo, lines in LINES.items():
        for path, form in lines:
            p = os.path.join(stage, repo, path)
            s = open(p, encoding="utf-8").read()
            a, b = form.format(v=PREV), form.format(v=VER)
            if s.count(a) != 1:
                raise SystemExit("%s %s: the %s line found %d times" % (repo, path, PREV, s.count(a)))
            todo.append((p, s.replace(a, b)))
    for p, s in todo:
        open(p, "w", encoding="utf-8", newline="").write(s)
    for repo in LINES:
        shutil.copyfile(page, os.path.join(stage, repo, "phaistos.html"))
        shutil.copyfile(side, os.path.join(stage, repo, "carried-ing-quiet-place-vale.txt"))
    print("Phaistos %s written into %d files, four pages and the four valleys beside them" % (VER, len(todo)))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
