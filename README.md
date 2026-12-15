# voona-social

Publicação do Instagram **@voona.ag** e dos perfis de clientes pela API oficial da Meta (app Voona Agency, portfólio Voona). Mesmo modelo do `atletyc-social`.

## Perfis
- `contas.json` lista os perfis. `@voona.ag` usa a raiz do repositório; cada cliente tem a própria pasta em `clientes/<perfil>/` com `fila.json`, `posts/` e `stories/`.
- Perfil com `"ativo": false` não publica pela agenda (ainda dá para testar pelo Publicar post).
- Cliente usa os segredos `IG_USER_ID_<SUFIXO>` e, se tiver token próprio, `IG_TOKEN_<SUFIXO>`; sem token próprio, usa o `IG_TOKEN` da Voona (o usuário do sistema precisa ter o perfil do cliente atribuído no portfólio Voona).
- @atletyq (sufixo ATLETYQ): o cliente compartilha o perfil com o portfólio Voona como parceiro; aprovação só de sócio da Atletyq (Bia ou Luan).

## Como funciona
- `posts/NN-nome/`: imagens do post (`01.png`, `02.png`…, na ordem do carrossel), `legenda.txt` e `meta.json` (`{"conta": "voona.ag", "formato": "feed"}` ou `"story"`).
- `fila.json`: data, hora (Bahia), aprovação e, para story, `"tipo": "story"` (usa a pasta `stories/`). **Só sai o que tem `"aprovado": true` e `"aprovado_por"`** (ok da Bia ou da Iasmim).
- **Agenda** (`agenda.yml`): roda a cada 15 min, das 7h às 22h45. Publica o post aprovado cuja hora chegou (até 6 h de atraso) e grava `publicacao.json` com o link.
- **Manual** (`publicar.yml`): Actions → Publicar post → Run workflow. Sem marcar "publicar", é teste: a Meta confere a imagem e a legenda, mas nada vai ao ar.
- **Verificar** (`verificar.yml`): teste só de leitura (@, seguidores, limite de publicação).
- **Imagens:** viram JPEG, ficam alguns segundos em `midia/` deste repositório público, a Meta baixa e o robô apaga.

## Segredos (Settings → Secrets and variables → Actions)
- `IG_USER_ID` = ID do @voona.ag no portfólio Voona
- `IG_TOKEN` = token do usuário do sistema "voona.ag" (Meta Business → Usuários do sistema → Gerar token; app Voona Agency; expiração Nunca)

Nunca coloque token em arquivo, chat ou commit. Se vazar: Meta Business → Usuários do sistema → Anular tokens, e gere outro.

## Limites da API
- Carrossel: até 10 imagens.
- Story: sem figurinhas (enquete, link); a frase vai na imagem.
- Música da biblioteca do Instagram não entra.
- Repositório público: os posts aprovados ficam visíveis aqui antes de sair.
