"""Escolhe o post da fila que deve sair agora.

Regra: aprovado=true, data e hora (Bahia) já chegaram, no máximo 6 h de atraso,
e ainda sem publicacao.json "publicado". Escreve post=<pasta> em $GITHUB_OUTPUT (vazio se nada).
"""
import json
import os
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

FUSO = ZoneInfo("America/Bahia")
agora = datetime.now(FUSO)
fila = json.loads(Path("fila.json").read_text(encoding="utf-8"))["posts"]

escolhido = ""
for item in fila:
    if not item.get("aprovado"):
        continue
    quando = datetime.strptime(f"{item['data']} {item.get('hora', '00:00')}", "%Y-%m-%d %H:%M").replace(tzinfo=FUSO)
    if quando > agora or agora - quando > timedelta(hours=6):
        continue
    reg = Path("posts") / item["post"] / "publicacao.json"
    if reg.exists() and json.loads(reg.read_text(encoding="utf-8")).get("modo") == "publicado":
        print(f"{item['post']}: já publicado, nada a fazer")
        continue
    escolhido = item["post"]
    break

print(f"agora {agora:%Y-%m-%d %H:%M} (Bahia) -> post: {escolhido or 'nenhum'}")
with open(os.environ.get("GITHUB_OUTPUT", "/dev/null"), "a", encoding="utf-8") as f:
    f.write(f"post={escolhido}\n")
