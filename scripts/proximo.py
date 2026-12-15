"""Escolhe o próximo item a publicar, entre todos os perfis ativos de contas.json.

Regra por item da fila.json de cada perfil: aprovado=true com aprovado_por preenchido, data e hora (Bahia)
já chegaram, no máximo 6 h de atraso (ou "tolerancia_h" do item), e ainda sem publicacao.json "publicado".
"tipo": "story" usa a pasta stories/; o padrão é posts/. Sai o mais antigo; o próximo sai na execução seguinte.
Escreve post, raiz, base, segredo e conta em $GITHUB_OUTPUT (post vazio se nada).
"""
import json
import os
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

FUSO = ZoneInfo("America/Bahia")
agora = datetime.now(FUSO)
if os.environ.get("AGORA"):  # teste: AGORA="2026-12-16 12:05"
    agora = datetime.strptime(os.environ["AGORA"], "%Y-%m-%d %H:%M").replace(tzinfo=FUSO)
contas = {k: v for k, v in json.loads(Path("contas.json").read_text(encoding="utf-8")).items() if not k.startswith("_")}

candidatos = []
for conta, cfg in contas.items():
    if not cfg.get("ativo"):
        continue
    raiz = Path(cfg["raiz"])
    fila = json.loads((raiz / "fila.json").read_text(encoding="utf-8"))["posts"]
    for item in fila:
        if not item.get("aprovado") or not item.get("aprovado_por"):
            continue
        quando = datetime.strptime(f"{item['data']} {item.get('hora', '00:00')}", "%Y-%m-%d %H:%M").replace(tzinfo=FUSO)
        if quando > agora or agora - quando > timedelta(hours=item.get("tolerancia_h", 6)):
            continue
        base = "stories" if item.get("tipo") == "story" else "posts"
        reg = raiz / base / item["post"] / "publicacao.json"
        if reg.exists() and json.loads(reg.read_text(encoding="utf-8")).get("modo") == "publicado":
            continue
        candidatos.append((quando, conta, cfg, base, item["post"]))

saida = {"post": "", "raiz": "", "base": "", "segredo": "", "conta": ""}
if candidatos:
    quando, conta, cfg, base, post = sorted(candidatos, key=lambda c: c[0])[0]
    saida = {"post": post, "raiz": cfg["raiz"], "base": base, "segredo": cfg.get("segredo", ""), "conta": conta}

print(f"agora {agora:%Y-%m-%d %H:%M} (Bahia) -> {saida['conta'] or '-'} {saida['base']}/{saida['post'] or 'nenhum'}")
with open(os.environ.get("GITHUB_OUTPUT", "/dev/null"), "a", encoding="utf-8") as f:
    for k, v in saida.items():
        f.write(f"{k}={v}\n")
