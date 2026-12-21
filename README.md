# shein-order-extractor-agent

Agent Google ADK 2 (Gemini Flash) qui ouvre les paniers Shein partagés par les clientes, en extrait les produits et les prix, puis prépare un message WhatsApp récapitulatif pour chaque cliente.

## Fonctionnement

```
orders/order.json  ──►  agent ADK  ──►  scripts/process_orders.py  ──►  scripts/generate_*_messages.py
(paniers à traiter)    (navigateur        (totaux par cliente,            (un message WhatsApp
                        Playwright)         results/updated_orders.json)     par cliente)
```

1. **Extraction (agent)** : l'agent lit les liens de panier, les ouvre dans un navigateur sans interface, change de région si les produits ne sont pas disponibles, et récupère nom, prix et quantité de chaque article.
2. **Calcul** : `process_orders.py` simplifie les données extraites et calcule les totaux.
3. **Messages** : `generate_whatsapp_messages.py` ou `generate_simple_messages.py` écrit un message par cliente dans `results/whatsapp_messages/`, plus un résumé.

## Structure

```
order_extractor_agent/
  agent.py               Agent principal (root_agent) et lancement en ligne de commande
  config.py              Modèle, dossier autorisé et délai de démarrage des serveurs MCP
  prompt.py              Instructions de l'agent
  tools.py               Outils MCP : système de fichiers et navigateur Playwright
tests/                   Tests pytest (démarrage réel des serveurs MCP, sans appel à Gemini)
prompts/                 Prompts de référence pour l'extraction des paniers
scripts/                 Traitement des commandes et génération des messages
orders/, results/        Données de travail (ignorées par Git : elles contiennent des données de clientes)
```

## Outils de l'agent

L'agent n'a pas d'outils maison : il utilise deux serveurs MCP lancés avec `npx`.
- `@modelcontextprotocol/server-filesystem` pour lire et écrire les fichiers JSON, limité au dossier du projet ;
- `@playwright/mcp` (sans interface, session isolée) pour naviguer sur Shein.

Node.js doit donc être installé en plus de Python 3.11 ou plus récent.

## Installation

```bash
python3.13 -m venv .venv      # ou : uv venv -p 3.13
source .venv/bin/activate
pip install -r requirements.txt
echo "GOOGLE_API_KEY=ta_cle" > .env
```

## Utilisation

```bash
# 1. Extraction des paniers
adk web                                   # interface ADK, choisir order_extractor_agent
# ou
python -m order_extractor_agent.agent orders/clientes.json carts/clientes.json

# 2. Totaux puis messages (à lancer depuis scripts/)
cd scripts
python process_orders.py
python generate_simple_messages.py
```

## Configuration (.env)

| Variable | Rôle |
|---|---|
| `GOOGLE_API_KEY` | Clé Google AI Studio (obligatoire) |
| `ADK_MODEL` | Modèle utilisé (par défaut `gemini-flash-latest`) |
| `MCP_TIMEOUT_SECONDS` | Délai de démarrage des serveurs MCP (60 s par défaut) |

## Tests

```bash
pytest   # vérifie l'agent et le démarrage des deux serveurs MCP
```

## Pistes d'amélioration

- Le taux de change (USD → MUR) est écrit en dur dans les scripts : le passer en paramètre.
- Ajouter des tests sur `process_orders.py` (calcul des totaux).
