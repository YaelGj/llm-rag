# TP3 — Construire l'index des fiches

Yaël Grosjean — yael.grosjean@protonmail.com

45 min

Coller toutes les fiches coûte trop de tokens. Vous construisez l'index qui retrouve les bons passages.

Données de départ : `corpus/`, `TP3/indexer.py`

- Ollama doit être démarré. L'index se calcule sur votre poste, sans appel à l'API.

## TP3.1 · Découper les fiches

1. Dans TP3/indexer.py, complétez `TODO(tp3-decoupe)` avec vos réglages, puis lancez `python TP3/indexer.py --decouper`.
2. Notez en R1 vos réglages, le nombre de passages et votre raison.

Indice : Slide « Découper les fiches en passages ».

Vous devez voir : le nombre de passages et leur longueur moyenne.

## TP3.2 · Calculer un cosinus

1. Lisez `PAIRES`. Prédisez, sans l'écrire : laquelle des paires 2 et 3 aura le score le plus haut ?
2. Complétez `TODO(tp3-cosinus)` avec numpy, puis lancez `python TP3/indexer.py --paires`.

Indice : Slide « Comparer deux vecteurs avec le cosinus ».

Vous devez voir : un score par paire, identique dans les deux colonnes.

## TP3.3 · Ajouter les préfixes de tâche

1. Complétez `TODO(tp3-prefixes)` dans la classe EmbeddingsAsymetriques, puis relancez `--paires`.
2. En R2, comparez l'écart entre les paires 2 et 3 dans chaque colonne, puis concluez.

Indice : Slide « Les préfixes de tâche ».

Vous devez voir : deux colonnes différentes.

## TP3.4 · Construire l'index

1. Complétez `TODO(tp3-index)`, puis lancez `python TP3/indexer.py`.

Indice : Slide « Interroger et recharger un index FAISS ».

Vous devez voir : index.faiss et index.pkl dans index/, un dossier que Git n'envoie pas.

## TP3.5 · Interroger l'index

1. Prédisez, sans l'écrire : laquelle des cinq questions de `QUESTIONS` aura la plus grande distance ? Lancez `python TP3/indexer.py --interroger` et remplissez R3.
2. Répondez en R4 : à quoi sert un index ?

Indice : Slide « Interroger et recharger un index FAISS ».

Vous devez voir : quatre passages par question, avec leur fiche et leur distance.

## Bonus

Facultatifs, à prendre dans l'ordre. Écrivez vos réponses à la fin de rendu.md.

1. **Changer la taille des passages** (prolonge « Découper les fiches »). Essayez 200, puis 2 000 caractères. Pour chaque réglage, notez la première fiche des cinq questions. Remettez ensuite vos réglages et reconstruisez l'index.
2. **Une bibliothèque municipale** (prolonge « Calculer un cosinus »). Une bibliothèque veut retrouver ses fiches de livres à partir d'une envie, comme « une histoire qui fait peur ». Écrivez trois paires, une de même sens, une avec un mot commun mais un autre sens, une sans rapport. Prédisez leur ordre, puis mesurez.
