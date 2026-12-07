"""Skills du projet Pokédex agentique.

Bibliothèque de fonctions réutilisées par les scripts.

Importé par :
    scripts/telecharger.py  -> extraire_fiche, choix
    scripts/construire.py   -> construire_df, choix
    scripts/analyser.py     -> couleurs_principales, types_separes
    app.py                  -> types_separes (via les données du CSV)
"""

import os
import re
import time

import pandas as pd
import requests
from bs4 import BeautifulSoup
from PIL import Image

# ================================================================ Réseau

def demander(url, stream=False):

  time.sleep(pause)

  r = requests.get(url, headers=headers, timeout=10, stream=stream)

  if r.status_code!= 200:
    print(r.status_code, url)
    return None

  return r


def recuperer_page(url, chemin):
  if os.path.exists(chemin):
    with open(chemin, "r", encoding="utf-8") as fichier:
      html = fichier.read()
      return html

  r = demander(url)
  if r is None:
    return None

  html = r.text
  with open(chemin, "w", encoding="utf-8") as fichier:
    fichier.write(html)
    return html


def page(url):

  nom = url.rstrip("/").split("/")[-1]
  chemin = nom + ".html"

  html = recuperer_page(url, chemin)
  if html is None:
    return None

  return good_soup(html, "html.parser")

# ================================================================ Extraction

def extraire_nombre(soup):
    tableau = soup.find("table", class_="vitals-table")
    if tableau is None:
        return np.nan

    for tr in tableau.find_all("tr"):
        th, td = tr.find("th"), tr.find("td")
        if th is None or td is None:
            continue
        if th.get_text(strip=True) == "Weight":
            match = re.search(r"([\d.]+)\s*kg", td.get_text(" ", strip=True))
            if match:
                return float(match.group(1))
            return np.nan

    return np.nan


def extraire_generation(texte):
  generation = re.search(r"introduced in Generation (\d+)", texte)
  if generation is None:
    return None

  return int(generation.group(1))


def extraire_texte(soup):

  main = soup.find("main")
  texte = main.find_all("p")

  return " ".join(p.get_text(strip=True) for p in texte)def extraire_texte(soup):
    

def telecharger_image(soup, chemin):

  if os.path.isfile(chemin):
    return str(chemin)
  else:
    print("Le fichier n'existe pas")

  main = soup.find("main")
  if main is None:
    return None

  img = main.find("img")
  if img is None or not img.get("src"):
    return None

  src = img.get("src")
  adresse = urljoin("https://pokemondb.net/", src)

  try:
    r = demander(adresse, stream=True)
    r.raise_for_status()
    im = Image.open(r.raw)
  except (requests.RequestException, OSError):
    return None

  try:
    im.save(chemin, format="PNG")
  except OSError:
    return None
  return str(chemin)


def extraire_fiche(url): 
    soup = page(url)
    if soup is None:
        return None
    tableau = soup.find("table", class_="vitals-table")

    numero = None
    types = None
    taille_m = np.nan
    poids_kg = np.nan

    if tableau is not None:
        for tr in tableau.find_all("tr"):
            th, td = tr.find("th"), tr.find("td")
            if th is None or td is None:
                continue
            data = th.get_text(strip=True)

            if "National" in data:
                match = re.search(r"#?(\d+)", td.get_text(strip=True))
                numero = int(match.group(1)) if match else None

            elif data == "Type":
                liens = td.find_all("a")
                if liens:
                    types = "/".join(
                        a.get_text(strip=True) or a.find("img")["alt"]
                        for a in liens
                    )
                else:
                    types = td.get_text(" ", strip=True)

            elif data == "Height":
                match = re.search(r"([\d.]+)\s*m\b", td.get_text(" ", strip=True))
                taille_m = float(match.group(1)) if match else np.nan

            elif data == "Weight":
                poids_kg = extraire_nombre(soup)


    nom = soup.find("h1").get_text(strip=True)
    texte = extraire_texte(soup)
    generation = extraire_generation(texte)
    chemin_image = f"donnees/images/{url.rstrip('/').split('/')[-1]}.png"

    return {
        "numero": numero,
        "nom": nom,
        "type": types,
        "generation": generation,
        "taille_m": taille_m,
        "poids_kg": poids_kg,
        "image": telecharger_image(soup, chemin_image),
        "texte": texte,
    }

# ================================================================ Tableau

def construire_df(adresses):
    fiches = []

    for url in adresses:
        fiche = extraire_fiche(url)
        if fiche is None:
            continue
        fiches.append(fiche)

    return pd.DataFrame(fiches)

# ================================================================ Analyse

def couleurs_principales(chemin, k=3, n=32, ecart=60, fond=240):
    
    im = Image.open(chemin).convert("RGB")
    im.thumbnail((100, 100))
    comptes = im.quantize(colors=n).convert("RGB").getcolors()
    couleurs = []
    for nombre, c in comptes:
        c = np.array(c)
        if c.min() > fond:
            continue
        if all(np.linalg.norm(c - g) > ecart for g in couleurs):
            couleurs.append(c)
        if len(couleurs) == k:
            break
    return [c.tolist() for c in couleurs]

