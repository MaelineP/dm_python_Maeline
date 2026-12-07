# Pokédex agentique

## Objectif :
L'objectif de cette structure agentique systématique est de construire une inerface Streamlit, qui scrape le site pokemondb.net, produit une visualisation interractive des élements scrappés (couleurs, données...) puis sauvegarde les informations dans des formats contraints tels que le format CSV ou autres. 

## Structure

    projet-pokemon/
├── README.md
├── agents/
│   ├── orchestrateur.toml
│   ├── scraper.toml
│   ├── transformation.toml
│   └── interface.toml
├── skills/
│   └── SKILL.md
├── scripts/
│   ├── telecharger.py
│   ├── construire.py
│   └── analyser.py
└── donnees/
    ├── html
    ├── images/
    └── pokemon.csv

## Les agents

- Orchestrateur (`agents_orchestor.toml`) : il coordonne les trois agents, vérifie chaque livrable et chaque données de sortie surtout et surtout que les contraintes soit bien respectées. Il est important car c'est par lui que vont arriver toutes les données créés par les différents agents. 

- Agent Scraper (`agents_scraper.toml`) : c'est l'agent qui scrape les fiches. Son but est de les extraires depuis le site puis de les télécharger avec `scripts/telecharger.py`. Il doit utiliser les skills que nous avons vu tels que `recuperer_page` et `extraire_fiche`. C'est le seul agent qui intervient sur le site donc il est important qu'il récupère correctement les données. 

- Agent Transformation (`agents_transformateur.toml`) : lance `scripts/construire.py` et `scripts/analyser.py`
  (skills : construire_df, couleurs_principales, types_separes).

- Agent Interface : écrit et lance `app.py`, qui lit uniquement
  `pokemon.csv` et `statistiques.json`.

## Skills (justifiés)
[le tableau ci-dessus]

## Garde-fous
[les règles de contraintes.json]

Vous rendrez une description de la structure agentique dans le readme.md du repo. Décrivez les skills et les agents en justifiant leur existence / utilité. Imposez la création de scripts intermédiaires, afin d'éviter que ce soit le LLM qui fasse tout le boulot.


## Utilisation
    python scripts/telecharger.py
    python scripts/construire.py
    python scripts/analyser.py
    streamlit run app.py

