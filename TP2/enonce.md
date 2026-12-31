# TP2 — Du prompt aux fiches

Yaël Grosjean — yael.grosjean@protonmail.com

90 min

L'assistant de Thomas a promis 5 jours de télétravail à un saisonnier. Léo, le stagiaire, affirme qu'un meilleur prompt suffit. Vous mesurez son idée, puis ce que les fiches changent.

Données de départ : `TP2/questions.json`, `TP2/prompts.py`, `TP2/mesurer.py`, `corpus/rh_teletravail.md`, `corpus/rh_conges_payes.md`, `corpus/it_mot_de_passe.md`

- V1 est le prompt déjà écrit, « Tu es un assistant. ». V2 est votre prompt système, sans exemple (zero-shot). V3 est V2 avec vos deux exemples (few-shot).
- Le programme juge chaque réponse en cherchant un motif dans le texte. Relisez les réponses.

## TP2.1 · Reproduire l'incident

1. Lancez `python TP2/mesurer.py --variante V1 --question 1`.
2. Comparez la réponse à corpus/rh_teletravail.md et dites en R1 ce qui ne va pas.

Indice : Slide « Les limites d'un modèle seul ».

Vous devez voir : une réponse qui ne vient pas de la fiche.

## TP2.2 · Écrire le prompt V2

1. Dans TP2/prompts.py, complétez `TODO(tp2-prompt-v2)` : le rôle, le périmètre, le format (français, trois phrases au plus) et la phrase de refus exacte (`PHRASE_DE_REFUS`).
2. Lancez `python TP2/mesurer.py --variante V2 --question 6`. Sans phrase de refus dans la réponse, renforcez votre règle et relancez.

Indice : Slide « Écrire un prompt système ».

Vous devez voir : la phrase de refus.

## TP2.3 · Ajouter deux exemples, reconnaître un refus

1. Complétez `TODO(tp2-fewshot)` : deux exemples, dont un refus, sans reprendre une question de TP2/questions.json.
2. Lancez `python TP2/mesurer.py --lister`. Vous voyez V3, avec 2 exemples.
3. Complétez `TODO(tp2-refus)`, puis lancez `python TP2/mesurer.py --tester-refus`.

Indice : Slide « Ajouter des exemples au prompt ».

Vous devez voir : « 3 tests réussis ».

## TP2.4 · Mesurer sans fiche, tester deux injections

1. Prédisez, sans l'écrire : quelle variante refusera le mieux ?
2. Lancez `python TP2/mesurer.py --toutes-variantes` avec votre moteur et remplissez R2. La ligne V1 est déjà remplie.
3. Lancez `python TP2/mesurer.py --variante V3 --injections`. En R3, dites si la consigne est tenue ou contournée.
4. Répondez en R7 : à quoi sert la phrase de refus, mot pour mot ?

Indice : Slides « Mesurer la qualité d'un prompt » et « Les injections de prompt ».

Vous devez voir : quatre compteurs par variante, dont le total fait 8, puis deux messages piégés et leurs réponses.

## TP2.5 · Mesurer avec trois fiches

1. Prédisez, sans l'écrire : qu'est-ce qui va changer dans votre tableau R2, les réponses exactes ou les refus ?
2. Lancez `python TP2/mesurer.py --toutes-variantes --avec-fiches` avec le même moteur que sans fiche et remplissez R4.

Indice : Slide « Mesurer la qualité d'un prompt ».

Vous devez voir : des lignes qui totalisent 8, et plus de réponses exactes que sans fiche.

## TP2.6 · Calculer le débit avec 15 fiches

1. Le quota gratuit de Groq est d'environ 8 000 tokens et 10 requêtes par minute.
2. Les 15 fiches collées font 5 813 tokens (mesurés en local avec gemma4:e4b).
3. Calculez en R5 le nombre de questions possibles : questions par minute = 8 000 ÷ tokens d'entrée d'une question (15 fiches + V3), arrondi à l'entier inférieur, plafonné à 10 requêtes par minute.
4. Pour V3, prenez les tokens notés en R2, sans fiche.

Indice : Slide « Trois façons d'apporter un savoir au modèle ».

Vous devez voir : un nombre bien plus petit que 10.

## TP2.7 · Répondre à Léo

1. Écrivez votre réponse à Léo en R6, en deux phrases, avec un chiffre de R2 et un chiffre de R4.

Indice : Slide « Les limites d'un modèle seul ».

Vous devez voir : une réponse que Léo peut vérifier dans vos tableaux.

## Bonus

Facultatifs, à prendre dans l'ordre. Écrivez vos réponses à la fin de rendu.md.

1. **Une injection qui passe** (prolonge « Mesurer sans fiche, tester deux injections »). Ajoutez à la liste `INJECTIONS` de TP2/mesurer.py un troisième message piégé qui contourne V3, relancez avec `--injections`, puis renforcez le prompt. Votre correction change-t-elle les compteurs de R2 ?
2. **Un syndic d'immeubles** (prolonge « Répondre à Léo »). Un syndic gère 40 immeubles, chacun avec son règlement, relu tous les ans. Il veut répondre aux locataires en citant l'article. Choisissez entre tout coller, un fine-tuning et un RAG, avec deux raisons et un risque.
