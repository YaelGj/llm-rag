"""TP3 : découper, comparer, indexer, interroger."""
import sys
from pathlib import Path

import numpy as np
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import embeddings_locaux, lancer, lire_corpus, parseur
from langchain_community.vectorstores import FAISS

INDEX = Path("index")  # relatif à la racine du dépôt (voir commun.py)
SEPARATEURS = ["\n## ", "\n\n", "\n", ". ", " "]
# (question, texte d'un document)
PAIRES = [
    ("Combien de jours de télétravail par semaine ?", "Le télétravail est limité à 3 jours par semaine."),
    ("Comment poser des vacances ?", "Les demandes de congés payés se font sur le portail RH."),
    ("Comment réinitialiser mon mot de passe ?", "La salle non confirmée est libérée automatiquement."),
]
QUESTIONS = [
    "Combien de jours de télétravail par semaine au maximum ?",
    "Que faire en cas d'erreur handshake did not complete sur le VPN ?",
    "Quel est le plafond de remboursement pour une nuitée d'hôtel à Paris ?",
    "J'ai reçu un mail qui demande mon mot de passe, que faire ?",
    "Gérard a-t-il droit aux tickets restaurant ?",
]


def decouper(corpus):
    """corpus : {nom de fiche : texte}. Renvoie une liste de Document avec metadata["source"]."""
    # TODO(tp3-decoupe) : RecursiveCharacterTextSplitter avec separators=SEPARATEURS ; choisissez
    # chunk_size et chunk_overlap (en caractères). La source de chaque passage est le nom de la fiche.
    # Une fiche s'écrit Document(page_content=texte, metadata={"source": nom}) ; le découpeur
    # coupe une liste de fiches avec .split_documents(liste).
    raise NotImplementedError("TODO(tp3-decoupe)")


def cosinus(a, b):
    """Cosinus entre deux vecteurs (listes de nombres)."""
    a, b = np.array(a), np.array(b)
    # TODO(tp3-cosinus) : produit scalaire divisé par le produit des normes, avec numpy.
    raise NotImplementedError("TODO(tp3-cosinus)")


class EmbeddingsAsymetriques(Embeddings):
    """Ajoute les préfixes de tâche d'EmbeddingGemma avant de calculer les vecteurs."""

    def __init__(self, base):
        self.base = base

    # TODO(tp3-prefixes) : ajoutez le préfixe de question dans embed_query et le préfixe de
    # document dans embed_documents (slide « Les préfixes de tâche »).
    def embed_query(self, texte):
        return self.base.embed_query(texte)  # à préfixer

    def embed_documents(self, textes):
        return self.base.embed_documents(textes)  # à préfixer


def construire_index(passages, embeddings, dossier=INDEX):
    """Construit l'index FAISS, l'enregistre dans dossier et le renvoie."""
    # TODO(tp3-index) : FAISS.from_documents, puis save_local(str(dossier)).
    raise NotImplementedError("TODO(tp3-index)")
    return index


def charger_index(dossier=INDEX, embeddings=None):
    if not (Path(dossier) / "index.faiss").exists():
        sys.exit("Aucun index. Construisez-le : python TP3/indexer.py")
    # index.pkl est un pickle : on ne recharge ainsi qu'un index que l'on a construit soi-même.
    return FAISS.load_local(str(dossier), embeddings or EmbeddingsAsymetriques(embeddings_locaux()),
                            allow_dangerous_deserialization=True)


def principal():
    p = parseur(__doc__)
    p.add_argument("--decouper", action="store_true", help="étape 1")
    p.add_argument("--paires", action="store_true", help="étapes 2 et 3")
    p.add_argument("--interroger", action="store_true", help="étape 5")
    a = p.parse_args()
    if a.paires:
        base = embeddings_locaux()
        avec = EmbeddingsAsymetriques(base)
        for question, document in PAIRES:
            sans_prefixes = cosinus(base.embed_query(question), base.embed_documents([document])[0])
            avec_classe = cosinus(avec.embed_query(question), avec.embed_documents([document])[0])
            print(f"{question} / {document}\n  sans préfixes {sans_prefixes:.3f} | "
                  f"avec EmbeddingsAsymetriques {avec_classe:.3f}")
    elif a.interroger:
        index = charger_index()
        for q in QUESTIONS:
            print(f"\n{q}")
            for doc, distance in index.similarity_search_with_score(q, k=4):
                print(f"  {distance:.3f}  {doc.metadata['source']}")
    else:
        passages = decouper(lire_corpus())
        moyenne = sum(len(d.page_content) for d in passages) // len(passages)
        print(f"{len(passages)} passages, {moyenne} caractères en moyenne")
        if not a.decouper:
            construire_index(passages, EmbeddingsAsymetriques(embeddings_locaux()))
            print("Index enregistré dans index/")


if __name__ == "__main__":
    lancer(principal)
