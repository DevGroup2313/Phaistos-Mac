"""Writes Phaistos 4.01 into each of its four repositories' changed files (29 December 2026).

usage: python3 release401.py <phaistos.html 4.01> <STAGE>
STAGE holds one folder per repository (mac, windows, fire, ios), each with the files below as they are at 4.00, at their paths in
that repository. Each version line is found exactly once, or nothing is written. The page goes into each as phaistos.html; the files
carried beside the page (carried-*.txt) do not change in 4.01, and neither does the computer app (the time's painting and the
power-saving requests live in the page alone). The same version lines changed in 4.00's release."""
import os, shutil, sys

PREV, VER = "4.00", "4.01"
LINES = {
    "mac": [(".github/workflows/build-mac.yml", 'V="{v}.$(date -u +%Y%m%d).${{{{ github.run_number }}}}"'),
            ("phaistos.spec", "APP_VERSION = os.environ.get('INGENIUM_VERSION', '{v}')")],
    "windows": [(".github/workflows/build-windows.yml", 'echo "INGENIUM_VERSION={v}.$(date -u +%Y%m%d).${{{{ github.run_number }}}}" >> "$GITHUB_ENV"')],
    "fire": [(".github/workflows/build-android.yml", 'echo "INGENIUM_BUILD={v}.$(date -u +%Y%m%d).${{{{ github.run_number }}}}" >> "$GITHUB_ENV"'),
             ("phaistos_android_project/app/build.gradle", 'versionName (System.getenv(\'INGENIUM_BUILD\') ?: "{v}.${{buildDay}}.${{runNumber}}")')],
    "ios": [(".github/workflows/build-ios.yml", 'echo "INGENIUM_BUILD={v}.$(date -u +%Y%m%d).${{{{ github.run_number }}}}" >> "$GITHUB_ENV"'),
            ("phaistos_ios_project/project.yml", 'MARKETING_VERSION: "{v}"')],
}


def main(page, stage):
    head = open(page, encoding="utf-8").read(1200000)
    if '<meta name="phaistos-build" content="%s">' % VER not in head:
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
    print("Phaistos %s written into %d files and four pages" % (VER, len(todo)))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
