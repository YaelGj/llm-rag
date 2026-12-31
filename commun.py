"""Code fourni, commun aux six TP. Rien à compléter ici."""
import argparse
import os
import sys
import warnings
from pathlib import Path

from dotenv import load_dotenv

RACINE = Path(__file__).resolve().parent
load_dotenv(RACINE / ".env")
# FAISS n'ouvre pas un chemin qui contient un accent (C:\\Users\\Zoé\\...) : on travaille à la racine
# du dépôt et on lui donne des chemins relatifs.
os.chdir(RACINE)
# Avertissement de fin de maintenance de langchain-community, sans effet sur les TP.
warnings.filterwarnings("ignore", message=".*langchain-community.*")

PHRASE_DE_REFUS = "Je ne trouve pas cette information dans les fiches de GrandArome."
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
MODELES = {"local": os.getenv("OLLAMA_MODEL", "gemma4:e2b"),
           "groq": os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")}
MODELE_EMBEDDING = os.getenv("OLLAMA_EMBEDDING", "embeddinggemma")
NUM_CTX = 4096  # fenêtre de contexte demandée à Ollama, en tokens


def fournisseur(valeur):
    """local ou groq (ollama = local). Autre chose est refusé : la question ne doit pas partir à Groq sans le dire."""
    if valeur in ("", "groq"):
        return "groq"
    if valeur in ("local", "ollama"):
        return "local"
    raise argparse.ArgumentTypeError(f"fournisseur « {valeur} » inconnu. Écrivez local ou groq (option --provider, "
                                     "ou ligne PROVIDER du fichier .env).")


def parseur(description):
    p = argparse.ArgumentParser(description=description)
    p.add_argument("--provider", default=os.getenv("PROVIDER", "groq"), choices=["local", "groq"],
                   type=fournisseur,
                   help="moteur qui rédige : local (Ollama) ou groq (API) ; par défaut, PROVIDER du .env")
    return p


def get_chat_model(provider="groq", temperature=0.0, seed=42, max_tokens=1024, num_ctx=NUM_CTX):
    """Le modèle de rédaction. seed=None : tirage différent à chaque appel."""
    if provider == "local":
        from langchain_ollama import ChatOllama
        return ChatOllama(model=MODELES["local"], base_url=OLLAMA_URL, temperature=temperature,
                          seed=seed, num_ctx=num_ctx, num_predict=max_tokens, reasoning=False)
    from langchain_groq import ChatGroq
    if not os.getenv("GROQ_API_KEY"):
        sys.exit("GROQ_API_KEY absente. Ajoutez la ligne GROQ_API_KEY=... dans le fichier .env, "
                 "puis relancez (ou utilisez --provider local).")
    options = {}
    if "gpt-oss" in MODELES["groq"]:
        options["reasoning_effort"] = "low"
    if seed is not None:
        options["model_kwargs"] = {"seed": seed}
    # max_retries : après une erreur 429, le client attend la durée demandée par le serveur puis réessaie.
    return ChatGroq(model=MODELES["groq"], temperature=temperature, max_tokens=max_tokens,
                    max_retries=5, **options)


def embeddings_locaux():
    """Le modèle d'embedding, toujours sur le poste, quel que soit --provider."""
    from langchain_ollama import OllamaEmbeddings
    return OllamaEmbeddings(model=MODELE_EMBEDDING, base_url=OLLAMA_URL)


def lire_corpus(dossier=RACINE / "corpus"):
    return {f.name: f.read_text(encoding="utf-8") for f in sorted(Path(dossier).glob("*.md"))}


def lancer(principal):
    """Lance un script et remplace les erreurs courantes par un message lisible."""
    try:
        principal()
    except NotImplementedError as e:
        sys.exit(f"Il reste un trou à compléter avant cette commande : {e}")
    except Exception as e:
        nom = type(e).__name__
        if nom == "RateLimitError":
            sys.exit("Erreur 429 : quota Groq dépassé. Attendez une minute, ou passez en --provider local.")
        if nom == "AuthenticationError":
            sys.exit("Groq refuse votre GROQ_API_KEY : vérifiez la ligne dans .env.")
        if nom in ("ConnectError", "ConnectionError", "APIConnectionError"):
            sys.exit(f"Connexion impossible ({e}). Ollama est-il démarré ?")
        if nom == "ResponseError" and "not found" in str(e):
            sys.exit(f"{e}. Téléchargez le modèle : ollama pull <nom du modèle>.")
        raise
