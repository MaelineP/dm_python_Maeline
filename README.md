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
│   ├── former.py
│   └── analyser.py
└── donnees/
    ├── html
    ├── images/
    └── pokemon.csv

## Les agents

- Orchestrateur (`agents_orchestor.toml`) : il coordonne les trois agents, vérifie chaque livrable et chaque données de sortie surtout et surtout que les contraintes soit bien respectées. Il est important car c'est par lui que vont arriver toutes les données créés par les différents agents. 

- Agent Scraper (`agents_scraper.toml`) : c'est l'agent qui scrape les fiches. Son but est de les extraires depuis le site puis de les télécharger avec `scripts/telecharger.py`. Il doit utiliser les skills que nous avons vu tels que `recuperer_page` et `extraire_fiche`. C'est le seul agent qui intervient sur le site donc il est important qu'il récupère correctement les données. 

- Agent Transformation (`agents_transformateur.toml`) : il transforme les données scrappées en données plus propres notamment en fichier contraint comme le CSV. Il lance deux scripts : le `scripts/former.py` qui forme les fichiers et les données scrapées dans un tableau propre, il appelle notamment `extraire_fiche`, puis le `scripts/analyser.py` qui prend le CSV de sortie et ajoute les couleurs et calcule les statistiques (comme ce que l'on a pu voir avec les graphiques). Ainsi, l'agent transforme les données, il prends les fiches produites par l'agent précédent, écrit les résultats dans un CSV, il vérifie ce qu'il a produit dans le fichier puis l'enrichit de nouveau avec des nouvelles données. 

- Agent Interface (`agents_interface.toml`) : c'est l'agent qui va produire l'interface Streamlit. Il rédige tout d'abord le fichier Streamlit avec pour source unique le CSV produit et rend les chaînes de caractères utilisables. Il lance ensuite l'app (`app.py`) avec un `uv run streamlit run app.py` comme nous l'avons vu.

## Skills 
Les skills doivent renvoyer aux fonctions que nous avons créer au travers du devoir. Ils permettent en effet de réaliser et de scrapper les données du site et de nourrir ainsi la plupart des agents. 

Voici la liste des fonctions : 

- `demander` et `recuperer_page` : la première fonction télécharge la page, l'autre lit le fichier et le télécharge s'il n'existe pas.
- `extraire_fiche` et `telecharger_image` : extrait l'html de la fiche et extrait l'image de la balise. 
- `couleur_principale` : utilse pour les données couleurs à rajouter et pour les données quantitatives. 
- `construire_df` : liste les adresses et créer le DataFrame 

## Garde-fous
[les règles de contraintes.json]

Vous rendrez une description de la structure agentique dans le readme.md du repo. Décrivez les skills et les agents en justifiant leur existence / utilité. Imposez la création de scripts intermédiaires, afin d'éviter que ce soit le LLM qui fasse tout le boulot.


## Utilisation
    python scripts/telecharger.py
    python scripts/construire.py
    python scripts/analyser.py
    streamlit run app.py

