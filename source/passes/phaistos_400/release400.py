"""Writes Phaistos 4.00 into each of its four repositories' changed files (29 December 2026).

usage: python3 release400.py <phaistos.html 4.00> <CARRIED> <STAGE>
STAGE holds one folder per repository (mac, windows, fire, ios), each with the files below as they are at 3.99, at their paths in
that repository. Each version line is found exactly once, or nothing is written. The page goes into each as phaistos.html, and with
it the lake's three files carried beside it (CARRIED: carried-ing-quiet-place-lake.txt, _lake_b.txt and _lake_c.txt, as
phaistos400.py wrote them), each checked against the size and fingerprint the page names for it."""
import ast, hashlib, os, re, shutil, subprocess, sys, tempfile

PREV, VER = "3.99", "4.00"
LINES = {
    "mac": [(".github/workflows/build-mac.yml", 'V="{v}.$(date -u +%Y%m%d).${{{{ github.run_number }}}}"'),
            ("phaistos.spec", "APP_VERSION = os.environ.get('INGENIUM_VERSION', '{v}')")],
    "windows": [(".github/workflows/build-windows.yml", 'echo "INGENIUM_VERSION={v}.$(date -u +%Y%m%d).${{{{ github.run_number }}}}" >> "$GITHUB_ENV"')],
    "fire": [(".github/workflows/build-android.yml", 'echo "INGENIUM_BUILD={v}.$(date -u +%Y%m%d).${{{{ github.run_number }}}}" >> "$GITHUB_ENV"'),
             ("phaistos_android_project/app/build.gradle", 'versionName (System.getenv(\'INGENIUM_BUILD\') ?: "{v}.${{buildDay}}.${{runNumber}}")')],
    "ios": [(".github/workflows/build-ios.yml", 'echo "INGENIUM_BUILD={v}.$(date -u +%Y%m%d).${{{{ github.run_number }}}}" >> "$GITHUB_ENV"'),
            ("phaistos_ios_project/project.yml", 'MARKETING_VERSION: "{v}"')],
}


LAKE = ("carried-ing-quiet-place-lake.txt", "carried-ing-quiet-place-lake_b.txt", "carried-ing-quiet-place-lake_c.txt")


def main(page, carried, stage):
    pg = open(page, encoding="utf-8").read()
    if '<meta name="phaistos-build" content="%s">' % VER not in pg[:1200000]:
        raise SystemExit("the page given is not Phaistos " + VER)
    for name in LAKE:
        data = open(os.path.join(carried, name), "rb").read()
        m = re.search(r'data-side="%s" data-side-sha256="([0-9a-f]{64})" data-defer-bytes="(\d+)"' % re.escape(name), pg)
        if not m or m.group(1) != hashlib.sha256(data).hexdigest() or int(m.group(2)) != len(data):
            raise SystemExit("%s is not the file the page names (its size or fingerprint)" % name)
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
        for name in LAKE:
            shutil.copyfile(os.path.join(carried, name), os.path.join(stage, repo, name))
    print("Phaistos %s written into %d files, four pages and their lake's three files" % (VER, len(todo)))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3])
