# Pokédex agentique

## Objectif :
L'objectif de cette structure agentique est de scraper le site pokemondb.net, en produire des données
contraintes (CSV/JSON) et une interface Streamlit interactive.

## Structure
- Orchestrateur : il coordonne les agents et vérifie chaque livrable.
- Agent Scraper : lance `scripts/telecharger.py` (skills : page, extraire_fiche).
- Agent Transformation : lance `scripts/construire.py` et `scripts/analyser.py`
  (skills : construire_df, couleurs_principales, types_separes).
- Agent Interface : écrit et lance `app.py`, qui lit uniquement
  `pokemon.csv` et `statistiques.json`.

## Skills (justifiés)
[le tableau ci-dessus]

## Garde-fous
[les règles de contraintes.json]

## Utilisation
    python scripts/telecharger.py
    python scripts/construire.py
    python scripts/analyser.py
    streamlit run app.py

    projet-pokemon/
├── README.md
├── agents/
│   ├── orchestrateur.toml
│   ├── scraper.toml
│   ├── transformation.toml
│   └── interface.toml
├── src/
│   └── skills.py
├── scripts/
│   ├── telecharger.py
│   ├── construire.py
│   └── analyser.py
├── app.py
├── contraintes.json
└── donnees/
    ├── *.html
    ├── images/
    ├── pokemon.csv
    └── statistiques.json