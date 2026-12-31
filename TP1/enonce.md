# TP1 — Appeler un LLM

Yaël Grosjean — yael.grosjean@protonmail.com

110 min

Thomas veut savoir si un modèle peut répondre aux salariés de GrandArome, puis trier les tickets du support. Vous testez le modèle seul, sur vos deux moteurs.

Données de départ : `README.md`, `TP1/premiers_pas.py`, `data/tickets.json`, `TP1/classer.py`

## TP1.1 · Installer et choisir son moteur

1. Suivez la partie « Au début du TP1 » du README.
2. Envoyez maintenant le lien de votre dépôt avec le formulaire de rendu, dont l'adresse est dans le README.
3. Lisez votre mémoire vive et votre place libre. Si vous essayez le moteur local, chronométrez la première réponse. Réglez ensuite `PROVIDER` et `OLLAMA_MODEL` dans `.env`.
4. Notez vos constats et votre choix en R1. La première ligne est un exemple.

Indice : README, « Choisir son modèle ».

Vous devez voir : une réponse du modèle en français.

## TP1.2 · Écrire le premier appel

1. Complétez `TODO(tp1-appel)` dans TP1/premiers_pas.py.
2. Lancez `python TP1/premiers_pas.py --provider local`, puis `--provider groq`.

Indice : Commentaire du TODO et slide « Régler temperature et seed ».

Vous devez voir : une réponse de chaque moteur et sa durée.

## TP1.3 · Changer la temperature

1. Prédisez, sans l'écrire : combien de réponses différentes sur 5 appels, à 0 puis à 1,2 ?
2. Complétez `TODO(tp1-temperature)`, sans seed, pour ne mesurer que la temperature.
3. Lancez `python TP1/premiers_pas.py --temperature` sur chaque moteur et remplissez R2.

Indice : Slide « Régler temperature et seed ».

Vous devez voir : un nombre de réponses distinctes par réglage.

## TP1.4 · Compter les tokens

1. Complétez `TODO(tp1-tokens)`, puis lancez `python TP1/premiers_pas.py --tokens` sur chaque moteur (R3).

Indice : Slide « Les tokens et la fenêtre de contexte ». Le moteur ajoute aussi des tokens de mise en forme.

Vous devez voir : un nombre pour le français et un pour l'anglais.

## TP1.5 · Poser une question interne

1. Lancez `python TP1/premiers_pas.py --question "Combien de jours de télétravail par semaine chez GrandArome ?"`.
2. Jugez la réponse en R4. Ne corrigez rien, le TP2 y revient.

Indice : Aucun code à écrire.

Vous devez voir : un aveu d'ignorance, ou un chiffre sans source.

## TP1.6 · Écrire le schéma du ticket

1. Dans TP1/classer.py, complétez `TODO(tp1-schema)` avec la catégorie (IT, RH, Paie ou Sécurité), l'urgence de 1 à 4 et un résumé court.
2. Complétez `TODO(tp1-structure)`, puis lancez `python TP1/classer.py --limite 3`.

Indice : Slide « Obtenir une réponse structurée avec Pydantic ».

Vous devez voir : 3 objets Ticket, sans erreur de validation.

## TP1.7 · Mesurer et comparer les moteurs

1. Prédisez, sans l'écrire : quel champ sera le mieux réussi, la catégorie ou l'urgence ?
2. Complétez `TODO(tp1-exactitude)`, avec un taux pour chaque champ.
3. Lancez `python TP1/classer.py --provider local`, puis `--provider groq`, et remplissez R5.
4. Choisissez votre moteur en R6, avec un chiffre du tableau.
5. Répondez en R7 : à quoi sert un schéma ?

Indice : Slides « Obtenir une réponse structurée avec Pydantic » et « Modèle local ou API ».

Vous devez voir : deux exactitudes et une latence médiane par moteur.

## Bonus

Facultatifs, à prendre dans l'ordre. Écrivez vos réponses à la fin de rendu.md.

1. **Un ticket hors des catégories** (prolonge « Écrire le schéma du ticket »). Classez « La machine à café fuit ». Que fait le schéma ? Ajoutez ce qu'il faut pour que le programme sache dire « aucune de ces catégories ».
2. **Un cabinet vétérinaire** (prolonge « Écrire le schéma du ticket »). Un cabinet vétérinaire reçoit des messages comme « Mon chat ne mange plus depuis deux jours ». Écrivez le schéma d'une demande de rendez-vous et testez-le sur trois messages, dont un vraiment urgent.
