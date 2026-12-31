"""Mission finale : l'assistant d'un loueur de vélos. Ce programme réutilise votre code des TP3 à TP6."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import RACINE, embeddings_locaux, get_chat_model, lancer, lire_corpus, parseur
from TP3.indexer import EmbeddingsAsymetriques, charger_index, construire_index, decouper
from TP4 import chaine
from TP5.evaluer import N, recall_at_k
from TP5.hybride import chercheur_hybride

DOSSIER = RACINE / "mission-finale"
INDEX = Path("index/mission")  # à part : l'index de vos TP n'est pas touché


def nettoyer(corpus):
    """corpus : {nom de fiche : texte}. Renvoie les fiches prêtes à être indexées."""
    # Étape 2 : à vous. Pour l'instant, rien n'est nettoyé.
    return corpus


def lire_questions(corpus):
    questions = json.loads((DOSSIER / "questions.json").read_text(encoding="utf-8"))
    for q in questions:
        if q["source_attendue"] not in corpus:
            sys.exit(f"questions.json : la fiche « {q['source_attendue']} » n'existe pas dans mission-finale/fiches/.")
    return questions


def mesurer(index, questions):
    """Affiche le recall de la recherche par vecteurs et de la recherche hybride."""
    passages = [index.docstore.search(i) for i in index.index_to_docstore_id.values()]
    rechercher = lambda q: index.similarity_search_with_score(q, k=N)
    for nom, recherche in (("vecteurs", rechercher), ("hybride", chercheur_hybride(passages, rechercher))):
        res = [(q["question"], q["source_attendue"], [d.metadata["source"] for d, _ in recherche(q["question"])])
               for q in questions]
        for k in (1, 2, 4):
            taux, ratees = recall_at_k(res, k)
            print(f"{nom}, recall@{k} = {taux:.0%}" + "".join(f"\n  ratée : {q}" for q in ratees))


def principal():
    p = parseur(__doc__)
    p.add_argument("question", nargs="?", help="une question à poser à l'assistant")
    p.add_argument("--indexer", action="store_true", help="étape 2")
    p.add_argument("--recall", action="store_true", help="étape 4")
    a = p.parse_args()
    corpus = lire_corpus(DOSSIER / "fiches")
    if a.indexer:
        passages = decouper(nettoyer(corpus))
        construire_index(passages, EmbeddingsAsymetriques(embeddings_locaux()), INDEX)
        print(f"{len(passages)} passages enregistrés dans {INDEX.as_posix()}/")
        return
    if not (INDEX / "index.faiss").exists():
        sys.exit("Aucun index. Construisez-le : python mission-finale/mission.py --indexer")
    index = charger_index(INDEX)
    if a.recall:
        mesurer(index, lire_questions(corpus))
    elif a.question:
        # votre prompt du TP4, avec le nom du nouveau client
        chaine.PROMPT_RAG = chaine.PROMPT_RAG.replace("GrandArome", "l'agence")
        r = chaine.construire_chaine(get_chat_model(a.provider), index).invoke(a.question)
        print(f"{r['reponse'].strip()}\n\nSources remontées : {', '.join(chaine.sources(r['passages']))}")
    else:
        p.print_help()


if __name__ == "__main__":
    lancer(principal)
