# TP5 — Mesurer et corriger la recherche

Yaël Grosjean — yael.grosjean@protonmail.com

50 min

Odile Grain, responsable qualité, refuse de déployer l'assistant sans chiffres. Vous mesurez la recherche, puis vous la corrigez.

Données de départ : `index/ (construit au TP3)`, `data/evaluation.json`, `data/hors_corpus.json`

- Si votre index manque, ajoutez `--index-de-secours` aux commandes de ce TP. Aucun appel à l'API.

## TP5.1 · Calculer le recall@k

1. Prédisez, sans l'écrire : sur 15 questions, combien auront la bonne fiche en premier ?
2. Complétez `TODO(tp5-recall)` dans TP5/evaluer.py, puis lancez `python TP5/evaluer.py --recall`.
3. Ouvrez la fiche attendue d'une question ratée. Dites en R1 ce qui l'éloigne de la question.

Indice : Slide « Mesurer la recherche avec recall@k ».

Vous devez voir : trois taux, et les questions ratées à k = 4.

## TP5.2 · Choisir le seuil de refus

1. Prédisez, sans l'écrire : les deux séries de distances vont-elles se recouvrir ? Lancez `python TP5/evaluer.py --distances`.
2. Complétez `TODO(tp5-seuil)`, le seuil et le décompte, puis lancez `python TP5/evaluer.py --seuil` (R2).

Indice : Slide « Refuser avec un seuil de distance ».

Vous devez voir : les refus corrects sur les pièges et les refus à tort sur le périmètre.

## TP5.3 · Passer à la recherche hybride

1. Prédisez, sans l'écrire : laquelle des questions ratées contient un mot rare, que BM25 peut retrouver ?
2. Complétez `TODO(tp5-rrf)` dans TP5/hybride.py, puis lancez `python TP5/hybride.py`.
3. Remplissez la ligne « hybride » de R1. En R3, dites quelles questions changent et grâce à quel mot.
4. Répondez en R4 : à quoi sert le recall ?

Indice : Slide « Fusionner deux classements avec RRF ».

Vous devez voir : le recall@k avant et après l'hybride.

## Bonus

Facultatifs, à prendre dans l'ordre. Écrivez vos réponses à la fin de rendu.md.

1. **Compter les refus du modèle** (prolonge « Choisir le seuil de refus »). Lancez `python TP5/evaluer.py --refus --provider local`. Un refus du modèle est la phrase de refus écrite sans que le seuil ait coupé avant. Le seuil est-il encore utile ? Avec `--provider groq`, comptez environ 21 appels.
2. **Un site de recettes** (prolonge « Passer à la recherche hybride »). Un site de recettes a une recherche par le sens et une recherche par mots. Écrivez cinq questions de visiteurs avec la recette attendue. Pour chacune, prédisez laquelle des deux recherches la rate, et pourquoi.
