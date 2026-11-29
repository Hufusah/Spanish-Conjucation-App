"""Build index.html (installable iPhone web app) from src/app.html + verbs.js.

Usage: python3 tools/build_site.py [artifact_out.html]
The optional argument also writes a skeleton-less copy for previewing as a claude.ai Artifact.
"""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
app = (root / "src/app.html").read_text(encoding="utf-8")
js = (root / "verbs.js").read_text(encoding="utf-8")
data = js[js.index("["):js.rindex("]") + 1]
app = app.replace("/*VERBS*/[]", data)

title = re.search(r"<title>.*?</title>\n", app).group(0)
body_part = app.replace(title, "").replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")
head_extra = """<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, user-scalable=no">
""" + title + """<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Conjuga">
<meta name="theme-color" content="#EDF0F6" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0A0F1D" media="(prefers-color-scheme: dark)">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" href="icons/icon-192.png">
<link rel="manifest" href="manifest.webmanifest">
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}[hidden]{display:none!important}</style>
"""
sw = """<script>
if ("serviceWorker" in navigator && location.protocol === "https:") {
  navigator.serviceWorker.register("sw.js", { updateViaCache: "none" }).then(function (r) { r.update(); }).catch(function () {});
  // When a new version takes over, reload once so it shows right away.
  var hadController = !!navigator.serviceWorker.controller, reloaded = false;
  navigator.serviceWorker.addEventListener("controllerchange", function () {
    if (hadController && !reloaded) { reloaded = true; location.reload(); }
  });
}
</script>
"""
# Split the style/markup so head-only tags land in <head>.
links = "".join(re.findall(r"<link [^>]*>\n", body_part))
body_part = re.sub(r"<link [^>]*>\n", "", body_part)
style = re.search(r"<style>.*?</style>\n", body_part, re.S).group(0)
body_part = body_part.replace(style, "")
html = ("<!doctype html>\n<html lang=\"es\">\n<head>\n" + head_extra + links + style +
        "</head>\n<body>\n" + body_part + sw + "</body>\n</html>\n")
(root / "index.html").write_text(html, encoding="utf-8")
print("wrote index.html", len(html))
if len(sys.argv) > 1:
    pathlib.Path(sys.argv[1]).write_text(app, encoding="utf-8")
    print("wrote", sys.argv[1])
