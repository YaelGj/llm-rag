# L'assistant de support de GrandArome

TP du module LLM et RAG · Yaël Grosjean — yael.grosjean@protonmail.com

GrandArome produit et vend du café. En six TP, vous construisez l'assistant qui répond aux salariés avec les fiches de `corpus/`, cite la fiche utilisée et refuse quand la réponse n'y est pas.

| TP | Énoncé |
|---|---|
| TP1 · Appeler un LLM | `TP1/enonce.md` |
| TP2 · Du prompt aux fiches | `TP2/enonce.md` |
| TP3 · Construire l'index des fiches | `TP3/enonce.md` |
| TP4 · Répondre en citant sa source | `TP4/enonce.md` |
| TP5 · Mesurer et corriger la recherche | `TP5/enonce.md` |
| TP6 · Protéger les données et conclure | `TP6/enonce.md` |

Le dossier `mission-finale/` sert après le TP6. Le formateur vous donne l'énoncé.

Les slides sont dans `support-cours.pdf`, les commandes utiles et les erreurs fréquentes dans `cheatsheet.pdf`.

## Pour tous les TP

- `guide-tp.html` vous guide : ouvrez cette page avec Edge ou Chrome et choisissez le dossier de votre dépôt. Elle montre les étapes et écrit vos réponses dans vos fichiers. Vous pouvez aussi les modifier à la main.
- Lancez les commandes dans PowerShell, à la racine du dépôt, avec `.venv` activé.
- Sans `--provider`, la ligne `PROVIDER` du fichier `.env` choisit le moteur.
- Si votre poste ne fait pas tourner de modèle local, travaillez avec `--provider groq` seul et écrivez « pas de moteur local » dans les lignes « local » de `rendu.md`. Si Groq ne marche pas chez vous, faites l'inverse : `--provider local` seul, et « pas de Groq » dans les lignes « groq ». Dans les deux cas, vous ne perdez aucun point.
- Erreur 429 : le quota de Groq est dépassé. Le programme attend et réessaie ; si l'erreur revient, attendez une minute ou passez en `--provider local`. Le quota gratuit est limité : environ 10 requêtes par minute et 100 par jour. Celui de votre compte est affiché sur console.groq.com, page Limits. Essayez sur une seule question avant de lancer une mesure complète. Un passage complet demande environ 28 requêtes au TP1, 36 au TP2 et 14 au TP4. Faites les bonus en `--provider local` si votre poste le permet.
- Contrôlez votre travail avec `python verifier.py 1` (le numéro du TP). Il dit « OK » ou l'étape à revoir. Il ne donne ni la réponse, ni une note.
- À la fin du TP : `git add .`, puis `git commit -m "TP1"`, puis `git push`. Au premier envoi, une fenêtre vous demande de vous connecter à GitHub.
- Chaque énoncé finit par deux bonus, pour ceux qui ont de l'avance. Ils sont facultatifs et ne rapportent pas de points.

Dès le TP1, donnez le lien de votre dépôt public avec le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfwUEf-WUC0jZeu_ZUeIJf6G3VKmNRUmF8S1NQZdPnoPDcTdA/viewform). Le correcteur lit vos fichiers, il n'exécute pas votre code.

## Fichiers de secours

Le TP4 utilise votre index du TP3. Si vous n'avez pas fini, le formateur vous donne le fichier résolu après le corrigé.

1. Faites d'abord votre commit : c'est lui qui est noté.
2. Remplacez ensuite votre fichier par celui du formateur, et écrivez « fichier de secours » en haut du `rendu.md` du TP dont vous remplacez le fichier.

## Au début du TP1 : installer et contrôler

Il vous faut Python 3.12, Git, VS Code et Ollama. Ollama sert à tous : les embeddings tournent sur votre poste. Dans PowerShell, installez seulement ce qui vous manque, puis fermez et rouvrez PowerShell :

```powershell
winget install -e --id Python.Python.3.12
winget install -e --id Git.Git
winget install -e --id Microsoft.VisualStudioCode
winget install -e --id Ollama.Ollama
```

Sans winget, prenez les installateurs sur python.org, git-scm.com, code.visualstudio.com et ollama.com. Si Git est neuf, dites-lui qui vous êtes :

```powershell
git config --global user.name "Prénom Nom"
git config --global user.email "votre adresse de compte GitHub"
```

1. Sur la page GitHub du dépôt modèle, cliquez sur « Use this template » et créez votre dépôt en **public**. Un dépôt par élève, même en binôme.
2. Clonez-le, puis ouvrez le dossier dans VS Code : `git clone <adresse de votre dépôt>`.
3. Dans le terminal PowerShell, à la racine du dépôt :

    ```powershell
    py -3.12 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    ollama pull embeddinggemma
    Copy-Item .env.example .env
    ```

    Si PowerShell refuse d'exécuter le script, lancez `Set-ExecutionPolicy -Scope Process RemoteSigned`, puis recommencez.
4. Créez votre compte gratuit sur console.groq.com, créez une valeur `GROQ_API_KEY` et collez-la dans `.env`. Le fichier `.env` reste sur votre poste.
5. Contrôlez :

    ```powershell
    python --version
    ollama list
    python -c "import commun; print(commun.get_chat_model('groq').invoke('Bonjour').content)"
    ```

    Vous devez voir Python 3.12, `embeddinggemma` dans la liste et une réponse du modèle.

## Choisir son modèle

Au départ, `.env` utilise Groq : rien à télécharger de plus pour commencer. Si vous voulez aussi un modèle local (4,6 Go ou plus), lancez son téléchargement, puis continuez le TP1 avec Groq. Pour faire aussi tourner un modèle chez vous, lisez la mémoire vive dans le Gestionnaire des tâches (onglet Performance, « Mémoire ») et la place libre dans l'Explorateur, sous « Ce PC ».

| Ce que vous constatez sur votre poste | Ce que vous mettez dans `.env` |
|---|---|
| Moins de 16 Go de mémoire vive (ordre de grandeur) | `PROVIDER=groq` |
| Moins de 10 Go libres sur le disque (ordre de grandeur) | `PROVIDER=groq`, sans télécharger de modèle de rédaction |
| 16 Go ou plus, et de la place | `ollama pull gemma4:e2b`, puis `PROVIDER=local` et `OLLAMA_MODEL=gemma4:e2b` |
| La première question en local prend plus de 60 secondes (ordre de grandeur) | `PROVIDER=groq` |
| `gemma4:e2b` répond vite et il vous reste de la mémoire | vous pouvez essayer `OLLAMA_MODEL=gemma4:e4b` |

| Modèle | Téléchargement | Source |
|---|---|---|
| `gemma4:e2b` | 4,6 Go (4,6 à 7,5 Go selon la version) | ollama.com/library/gemma4/tags |
| `gemma4:e4b` | 6,6 Go (6,6 à 9,5 Go selon la version) | ollama.com/library/gemma4/tags |
| `embeddinggemma` | 622 Mo | ollama.com/library/embeddinggemma |

Pour mesurer le temps de la première réponse : `ollama run gemma4:e2b "Bonjour, qui es-tu ?"`

## Les deux moteurs

- `--provider local` : le modèle tourne sur votre poste avec Ollama.
- `--provider groq` : le modèle tourne chez Groq. Groq est un service propriétaire, gratuit dans les limites de son quota, qui héberge des modèles à poids ouverts. Vos questions et les passages envoyés quittent votre poste.

Les embeddings sont toujours calculés sur votre poste.

Licences des modèles : Gemma 4 et gpt-oss sont sous Apache 2.0. EmbeddingGemma est à poids ouverts, sous les conditions d'utilisation Gemma, qui ne sont pas une licence open source.
