"""Writes Phaistos 3.97 into each of its four repositories' changed files (29 December 2026).

usage: python3 release397.py <phaistos.html 3.97> <STAGE>
STAGE holds one folder per repository (mac, windows, fire, ios), each with the files below as they are at 3.96, at their paths in
that repository. Each version line is found exactly once, or nothing is written. The page goes into each as phaistos.html; the files
carried beside the page (carried-*.txt) do not change in 3.97. The same version lines changed in 3.96's release.
3.97 also gives the computer app its side of Opes, further (opes_app397.py, beside this file): phaistos_app.py in Phaistos-Mac and in
Phaistos-Windows, each patched in place and checked to read as Python, or nothing is written."""
import ast, os, shutil, subprocess, sys, tempfile

PREV, VER = "3.96", "3.97"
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
    if '<meta name="phaistos-build" content="%s">' % VER not in open(page, encoding="utf-8").read(400000 * 3):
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
    # the computer app's side of Opes, further, in each repository that builds a computer app
    here = os.path.dirname(os.path.abspath(__file__))
    apps = []
    for repo in ("mac", "windows"):
        p = os.path.join(stage, repo, "phaistos_app.py")
        tmp = tempfile.mkdtemp(prefix="phx397-app-")
        t = os.path.join(tmp, "phaistos_app.py")
        shutil.copyfile(p, t)
        r = subprocess.run([sys.executable, "-I", os.path.join(here, "opes_app397.py"), t], capture_output=True, text=True)
        if r.returncode != 0 or "patched" not in r.stdout:
            raise SystemExit("%s phaistos_app.py: %s" % (repo, (r.stderr or r.stdout).strip()[-300:]))
        a = open(t, encoding="utf-8").read()
        ast.parse(a)
        apps.append((p, a))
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
