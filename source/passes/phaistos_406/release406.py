"""Writes Phaistos 4.06 into each of its four repositories' changed files (29 December 2026).

usage: python3 release406.py <phaistos.html 4.06> <STAGE>
STAGE holds one folder per repository (mac, windows, fire, ios), each with the files below as they are at 4.05, at their paths in
that repository. Each version line is found exactly once, or nothing is written. The page goes into each as phaistos.html; the files
carried beside the page (carried-*.txt) do not change in 4.06. The computer app (phaistos_app.py, in Phaistos-Mac and Phaistos-Windows)
gains its side of Blender 5.0, 5.1 and 5.2 (blenders406.py, beside this file)."""
import ast, os, shutil, subprocess, sys, tempfile

PREV, VER = "4.05", "4.06"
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
    pg = open(page, encoding="utf-8").read()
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
    # the computer app's side of Blender 5.0, 5.1 and 5.2, in each repository that builds a computer app: made and checked first
    here = os.path.dirname(os.path.abspath(__file__))
    apps = []
    for repo in ("mac", "windows"):
        p = os.path.join(stage, repo, "phaistos_app.py")
        tmp = tempfile.mkdtemp(prefix="phx406-app-")
        try:
            t = os.path.join(tmp, "phaistos_app.py")
            shutil.copyfile(p, t)
            r = subprocess.run([sys.executable, "-I", os.path.join(here, "blenders406.py"), t], capture_output=True, text=True)
            if r.returncode != 0 or not r.stdout.startswith("patched"):
                raise SystemExit("%s phaistos_app.py: %s" % (repo, (r.stderr or r.stdout).strip()[-300:]))
            a = open(t, encoding="utf-8").read()
            ast.parse(a)
            apps.append((p, a))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    for p, s in todo + apps:
        open(p, "w", encoding="utf-8", newline="").write(s)
    for repo in LINES:
        shutil.copyfile(page, os.path.join(stage, repo, "phaistos.html"))
    print("Phaistos %s written into %d files, two computer apps and four pages" % (VER, len(todo)))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
