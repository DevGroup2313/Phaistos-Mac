"""Phaistos 3.7 (30 November 2026): Phaistos for iPhone and iPad, its own repository (Phaistos-IOS) made from Ingenium's iPhone project.

Her words: "I want you to build the Iphone/Ipad ipa app on GitHub for Phaistos since it was never built only the APK one was built." The
repository was empty. This writes into it, from Ingenium's own iPhone and iPad project (Ingenium-Android-fire/ingenium_ios_project) and
its build on GitHub, renamed for Phaistos:

  - the app Phaistos (com.yannieforest.phaistos), its name on the home screen and in Settings, its own icon (the Carved Phi in gold on
    its tile, made by make_phaistos.py's pictures), its page phaistos.html, its version (make_phaistos.VERSION);
  - nothing of its owner's: no owner keys in self.json;
  - what stays as it is, on purpose: the words two apps of the family speak when one lends its models to another ("app": "Ingenium"),
    the engine's own framework (IngeniumEngine.xcframework, built in the workflow) and the private address the page is served from
    inside the app (ingenium://app/), which no one sees and the page does not read;
  - the workflow: it builds on every push that changes the page or the project, tests the app in the iPhone simulator, and puts
    Phaistos-iPhone-iPad-unsigned.ipa on the repository's Releases page, as Ingenium's does (sign it with your Apple ID to install).

    python3 make_ios.py            (Ingenium-Android-fire, Phaistos-Fire-Tab and Phaistos-IOS side by side under /home/user)

27 December 2026: an optional step, kept in Phaistos's own repository (source/make) since the owner's rule that each app stands on its
own. It reads Ingenium's repositories by its nature (it brings in a newer copy of something Ingenium has), and Phaistos never needs it
to be built: see ../README.md.
"""
import json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_phaistos import VERSION  # noqa: E402

SRC = "/home/user/Ingenium-Android-fire"
TAB = "/home/user/Phaistos-Fire-Tab"
OUT = "/home/user/Phaistos-IOS"
KEEP = ['(h["app"] as? String) == "Ingenium"', 'req.setValue("Ingenium", forHTTPHeaderField: "User-Agent")', "IngeniumEngine",
        'static let scheme = "ingenium"', "ingenium://"]


def rename(s):
    marks = {}
    for i, k in enumerate(KEEP):
        if k in s:
            m = "\u0000K%d\u0000" % i
            marks[m] = k
            s = s.replace(k, m)
    s = s.replace("ingenium_ios_project", "phaistos_ios_project").replace("ingenium.html", "phaistos.html")
    s = s.replace("com.yannieforest.ingenium", "com.yannieforest.phaistos")
    s = s.replace("Ingenium-Bridging-Header", "Phaistos-Bridging-Header").replace("Ingenium.xcodeproj", "Phaistos.xcodeproj").replace("Ingenium.app", "Phaistos.app")
    s = s.replace("Ingenium's", "Phaistos's")
    s = re.sub(r"(?<![-\w])Ingenium(?![-\w])", "Phaistos", s)
    s = s.replace("INGENIUM  |  Copyright", "PHAISTOS  |  Copyright")
    for m, k in marks.items():
        s = s.replace(m, k)
    return s


def copy_tree(src, dst, text=True):
    for root, dirs, files in os.walk(src):
        rel = os.path.relpath(root, src)
        rel2 = "/".join("Phaistos" if part == "Ingenium" else part for part in rel.split(os.sep)) if rel != "." else ""
        os.makedirs(os.path.join(dst, rel2), exist_ok=True)
        for f in files:
            sp = os.path.join(root, f)
            f2 = f.replace("Ingenium-Bridging-Header", "Phaistos-Bridging-Header")
            dp = os.path.join(dst, rel2, f2)
            if text and os.path.splitext(f)[1] in (".swift", ".h", ".plist", ".yml", ".sh", ".txt", ".html", ".json", ".md", ".py", ".cmake") or f == "CMakeLists.txt":
                t = open(sp, encoding="utf-8").read()
                open(dp, "w", encoding="utf-8").write(rename(t))
            else:
                shutil.copy2(sp, dp)
            if os.access(sp, os.X_OK):
                os.chmod(dp, 0o755)


def main():
    if not os.path.isdir(os.path.join(OUT, ".git")):
        sys.exit("make_ios.py: %s is not a clone of Phaistos-IOS" % OUT)
    proj = os.path.join(OUT, "phaistos_ios_project")
    if os.path.isdir(proj):
        shutil.rmtree(proj)
    copy_tree(os.path.join(SRC, "ingenium_ios_project"), proj)
    # its version, its icon and its release (nothing of its owner's)
    py = os.path.join(proj, "project.yml")
    t = open(py, encoding="utf-8").read()
    t, n = re.subn(r'MARKETING_VERSION: "[0-9.]+"', 'MARKETING_VERSION: "%s"' % VERSION, t)
    if n != 1:
        sys.exit("make_ios.py: project.yml: the version was not found once")
    open(py, "w", encoding="utf-8").write(t)
    json.dump({"release": "", "keys": []}, open(os.path.join(proj, "Phaistos", "self.json"), "w"), indent=1)
    icon = os.path.join(HERE, "icons", "phi", "icon_1024.png")
    if os.path.exists(os.path.join(TAB, "phaistos_android_project")):
        # the tablet's own launcher icon is the same tile; the iPhone's is made from Phaistos's pictures, as the home screen's is
        pass
    # 3.9: the icon is the Carved Phi in its own gold, large, on the light pearl porcelain of the 3D medallions (pearl_icon.py); never the
    # yellow tile with a small logo of 3.7 (her words: "why did you add this stupid yellow background instead of the gold ... bring it back
    # now for the Iphone builds or at least replace it with the light pearl design of Phaistos 3D headers")
    import pearl_icon
    pearl_icon.icon(os.path.join(proj, "Phaistos", "Assets.xcassets", "AppIcon.appiconset", "icon-1024.png"))
    # the page, the tools the build uses, the models list and the papers
    shutil.copy2("/home/user/Phaistos-Mac/phaistos.html", os.path.join(OUT, "phaistos.html"))
    tools = os.path.join(OUT, "tools")
    if os.path.isdir(tools):
        shutil.rmtree(tools)
    shutil.copytree(os.path.join(TAB, "tools"), tools)
    # 3.8: the tools come from the tablet's repository, where the iPhone project's own folder still had its old name; here it is Phaistos
    # (the second build on GitHub stopped there, 30 November 2026: "No such file or directory: phaistos_ios_project/Ingenium/Info.plist")
    for f in os.listdir(tools):
        fp = os.path.join(tools, f)
        if f.endswith(".py"):
            t = open(fp, encoding="utf-8").read()
            t2 = t.replace('"phaistos_ios_project", "Ingenium",', '"phaistos_ios_project", "Phaistos",').replace("phaistos_ios_project/Ingenium/", "phaistos_ios_project/Phaistos/")
            if t2 != t:
                open(fp, "w", encoding="utf-8").write(t2)
    if '"phaistos_ios_project", "Phaistos", "Info.plist"' not in open(os.path.join(tools, "apply_app_config.py"), encoding="utf-8").read():
        sys.exit("make_ios.py: tools/apply_app_config.py does not find the project's Info.plist")
    for f in ("mobile_models.json", "LICENCE.txt", "THIRD_PARTY_NOTICES.txt", "app.json"):
        if os.path.exists(os.path.join(TAB, f)):
            shutil.copy2(os.path.join(TAB, f), os.path.join(OUT, f))
    if os.path.isdir(os.path.join(TAB, "licences")):
        shutil.copytree(os.path.join(TAB, "licences"), os.path.join(OUT, "licences"), dirs_exist_ok=True)
    if os.path.isdir(os.path.join(SRC, "native")):
        shutil.copytree(os.path.join(SRC, "native"), os.path.join(OUT, "native"), dirs_exist_ok=True)
    # the workflow
    wd = os.path.join(OUT, ".github", "workflows")
    os.makedirs(wd, exist_ok=True)
    w = rename(open(os.path.join(SRC, ".github", "workflows", "build-ios.yml"), encoding="utf-8").read()).replace("Ingenium-iPhone-iPad-unsigned.ipa", "Phaistos-iPhone-iPad-unsigned.ipa")
    # the app's check of its own signed copy (7.64, SelfCore against Ingenium's own cases) is left out: Phaistos carries no owner keys, so its
    # copy is never signed, and those cases are Ingenium's (its first build on GitHub failed there, 30 November 2026)
    w, n0 = re.subn(r"      # 7\.64: the app's own check of its copy.*?(?=      - name: Get llama\.cpp)", "", w, flags=re.S)
    if n0 != 1:
        sys.exit("make_ios.py: the workflow's self-check step was not found once")
    w, n = re.subn(r"INGENIUM_BUILD=[0-9]+(?:\.[0-9]+)*\.\$\(date", "INGENIUM_BUILD=%s.$(date" % VERSION, w)
    if n < 1:
        sys.exit("make_ios.py: the workflow's build number was not found")
    open(os.path.join(wd, "build-ios.yml"), "w", encoding="utf-8").write(w)
    open(os.path.join(OUT, "README.md"), "w", encoding="utf-8").write(
        "# Phaistos for iPhone and iPad\n\nCopyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED: see LICENCE.txt.\n\n"
        "These files build **Phaistos** (app id `com.yannieforest.phaistos`) for iPhone and iPad. On GitHub, `.github/workflows/build-ios.yml` builds it "
        "whenever the page or the project changes, tests it in the iPhone simulator, and puts `Phaistos-iPhone-iPad-unsigned.ipa` on the Releases page. "
        "Apple requires every app to be signed before it installs: sign it with your own Apple ID (Sideloadly, AltStore or Xcode) and install it.\n")
    left = []
    for root, dirs, files in os.walk(proj):
        for f in files:
            if f.endswith((".swift", ".plist", ".yml", ".sh", ".json")):
                tt = open(os.path.join(root, f), encoding="utf-8").read()
                for m in re.finditer(r"(?<![-\w])Ingenium(?![-\w])", tt):
                    ctx = tt[max(0, m.start() - 40):m.end() + 40]
                    if not any(k.replace("ingenium://", "") and k in ctx for k in KEEP):
                        left.append((f, ctx.replace("\n", " ")))
    for f, c in left[:12]:
        print("  Ingenium still named in %s: %s" % (f, c))
    print("Phaistos %s for iPhone and iPad written into %s" % (VERSION, OUT))


if __name__ == "__main__":
    main()
