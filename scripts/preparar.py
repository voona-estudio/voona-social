"""Prepara as imagens de um post para a Meta: PNG/JPG da pasta viram JPEG em <pasta>/out/.

A API do Instagram só aceita JPEG. As imagens entram na ordem do nome (01.png, 02.png...).
Confere a proporção: feed de 4:5 a 1,91:1; story 9:16.
Uso: python scripts/preparar.py posts/01-apresentacao
"""
import json
import sys
from pathlib import Path

from PIL import Image

pasta = Path(sys.argv[1])
meta = json.loads((pasta / "meta.json").read_text(encoding="utf-8"))
story = meta.get("formato") == "story"
out = pasta / "out"
out.mkdir(exist_ok=True)
for velho in list(out.glob("*.jpg")) + list(out.glob("*.mp4")):
    velho.unlink()

if meta.get("formato") == "reel":
    import shutil
    shutil.copy(pasta / "video.mp4", out / "video.mp4")
    capa = pasta / "capa.png"
    if capa.exists():
        with Image.open(capa) as im:
            im.convert("RGB").save(out / "capa.jpg", "JPEG", quality=92)
    print(f"reel: video.mp4 ({(out / 'video.mp4').stat().st_size // 1024} KB) e capa -> out/")
    sys.exit(0)

fontes = sorted(p for p in pasta.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg"))
if not fontes:
    sys.exit(f"FAIL: nenhuma imagem em {pasta}")
for i, f in enumerate(fontes, 1):
    with Image.open(f) as im:
        w, h = im.size
        r = w / h
        if story and abs(r - 9 / 16) > 0.02:
            print(f"ALERTA: {f.name} {w}x{h} não é 9:16")
        if not story and not (0.795 <= r <= 1.915):
            sys.exit(f"FAIL: {f.name} {w}x{h} fora da proporção do feed (4:5 a 1,91:1)")
        im.convert("RGB").save(out / f"{i:02d}.jpg", "JPEG", quality=92, optimize=True)
    print(f"{f.name} ({w}x{h}) -> out/{i:02d}.jpg")
