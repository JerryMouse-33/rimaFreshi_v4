"""Refait rimaFreshi_telephone.html (tout en un fichier) puis le ZIP. Lancer : python3 outils/construire.py"""
import base64, json, pathlib, zipfile
R = pathlib.Path(__file__).resolve().parent.parent
h = (R / "index.html").read_text("utf8")
def rem(a, b):
    global h
    assert h.count(a) == 1, a
    h = h.replace(a, b)
images = {p.stem: "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode() for p in sorted((R / "images").glob("*.jpg"))}
rem('href="logo.jpg"', 'href="data:image/jpeg;base64,' + base64.b64encode((R / "logo.jpg").read_bytes()).decode() + '"')
rem('<link rel="icon" href="icone-192.png">', "")
rem('<script src="textes_kirundi.js"></script>', "<script>" + (R / "textes_kirundi.js").read_text("utf8") + "</script>")
rem("const IMAGES={};", "const IMAGES=" + json.dumps(images) + ";")
(R / "rimaFreshi_telephone.html").write_text(h, "utf8")
z = R.parent / (R.name + ".zip")
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
    for p in sorted(R.rglob("*")):
        if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts:
            f.write(p, pathlib.Path(R.name) / p.relative_to(R))
print("OK :", z)
