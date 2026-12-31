# TP6 — Protéger les données et conclure

Yaël Grosjean — yael.grosjean@protonmail.com

35 min

Thomas veut ajouter les tickets signés à l'index. Odile demande d'abord ce qui sort du poste, puis votre proposition finale.

Données de départ : `data/tickets_signes.json`, `TP6/anonymiser.py`

## TP6.1 · Dire ce qui sort du poste

1. Dites en R1, pour chaque donnée, si elle sort du poste avec `--provider groq`.
2. Lisez console.groq.com/docs/your-data et notez ce que Groq garde.

Indice : Slide « Quelles données quittent le poste ? ».

Vous devez voir : une réponse et une raison par donnée.

## TP6.2 · Anonymiser un ticket

1. Lisez data/tickets_signes.json. Prédisez, sans l'écrire : que vont rater des expressions régulières ?
2. Dans TP6/anonymiser.py, ajoutez le motif du matricule (`TODO(tp6-motifs)`), puis complétez `TODO(tp6-anonymiser)`.
3. Lancez `python TP6/anonymiser.py` et remplissez R2.

Indice : Slide « Masquer les données personnelles ».

Vous devez voir : aucun e-mail, téléphone ni matricule dans les lignes « Après ».

## TP6.3 · Conclure pour Odile

1. Remplissez en R3 votre proposition à Odile, avec un chiffre du TP4 ou du TP5 par choix.
2. Regardez au TP5 les questions sauvées par l'hybride. Votre seuil les laisse-t-il passer ? Dites en R3 ce qu'il faut encore essayer.
3. Répondez en R4 : à quoi sert d'anonymiser si tout reste en local ?

Indice : Vos rendus du TP4 (R2) et du TP5 (R1, R2 et R3), et `python TP5/evaluer.py --distances`. S'il vous manque un chiffre, prenez celui du corrigé.

Vous devez voir : une proposition qu'Odile peut vérifier dans vos rendus.

## Bonus

Facultatifs, à prendre dans l'ordre. Écrivez vos réponses à la fin de rendu.md.

1. **Faire repérer les noms par un modèle** (prolonge « Anonymiser un ticket »). Écrivez un prompt qui remplace les noms et les fonctions par `[PERSONNE]`, et testez-le en `--provider local`. Que rate-t-il encore ? Pourquoi ne pas faire ce travail avec Groq ?
2. **Un cabinet médical** (prolonge « Dire ce qui sort du poste »). Un cabinet médical veut un assistant qui lit les messages des patients. Listez les données qui sortiraient avec une API, dites lesquelles sont sensibles, puis choisissez un moteur et une première mesure de protection.
