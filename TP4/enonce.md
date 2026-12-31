# TP4 — Répondre en citant sa source

Yaël Grosjean — yael.grosjean@protonmail.com

45 min

Thomas veut que l'assistant réponde avec les fiches de GrandArome et cite celle qu'il a utilisée.

Données de départ : `index/ (construit au TP3)`, `data/evaluation.json`, `data/hors_corpus.json`, `TP4/chaine.py`

- Ollama doit rester démarré, même avec `--provider groq`, car la question passe par le modèle d'embedding.
- TP3 pas fini ? Demandez le fichier de secours `TP3/indexer.py` au formateur, puis lancez `python TP3/indexer.py`.

## TP4.1 · Écrire le prompt d'augmentation

1. Dans TP4/chaine.py, complétez `TODO(tp4-prompt-rag)` : trois règles et la phrase de refus du TP2. Gardez `{passages_colles}`.

Indice : Slide « Le prompt d'augmentation ».

Vous devez voir : trois règles qu'on peut cocher en lisant une réponse.

## TP4.2 · Assembler la chaîne

1. Complétez `TODO(tp4-chaine)`. La chaîne renvoie la réponse et les passages.
2. Lancez `python TP4/chaine.py "Combien de jours de télétravail par semaine au maximum ?"`.
3. Contrôlez la fiche citée et remplissez R1.

Indice : Slide « Assembler la chaîne RAG avec LCEL ».

Vous devez voir : une réponse avec une fiche entre crochets, puis les sources remontées.

## TP4.3 · Lancer le jeu sur les deux moteurs

1. Prédisez, sans l'écrire : quelle colonne de R2 sera la même sur les deux moteurs ?
2. Lancez `python TP4/chaine.py --jeu --provider local`, puis `--provider groq`, et remplissez R2.
3. Expliquez en R3 ce qui change et ce qui ne change pas.
4. Répondez en R4 : à quoi sert la fiche entre crochets ?

Indice : Slide « Afficher les sources d'une réponse ».

Vous devez voir : trois compteurs et une latence médiane par moteur.

## Bonus

Facultatifs, à prendre dans l'ordre. Écrivez vos réponses à la fin de rendu.md.

1. **Une page web pour l'assistant** (prolonge « Assembler la chaîne »). Installez Streamlit avec `pip install streamlit==1.68.0`. Écrivez TP4/app.py, qui affiche la réponse et ses sources, puis lancez `streamlit run TP4/app.py`.
2. **Un musée** (prolonge « Écrire le prompt d'augmentation »). Un musée veut un audioguide qui répond aux visiteurs. Écrivez trois fiches d'œuvres dans un dossier musee/, indexez-les dans index_musee/ et adaptez le prompt. Posez une question par fiche, et une question piège.
