"""TP5, étape 3 : recherche hybride, BM25 (mots) et vecteurs, fusionnés par leurs rangs."""
import re
import sys
from pathlib import Path

from rank_bm25 import BM25Okapi

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import lancer, parseur
from TP5.evaluer import N, chargeur, recall_at_k, resultats


def mots(texte):
    return re.findall(r"\w+", texte.lower())


def classement_bm25(passages):
    """Renvoie une fonction : question -> passages classés par BM25 (les N premiers)."""
    bm25 = BM25Okapi([mots(p.page_content) for p in passages])
    return lambda question: bm25.get_top_n(mots(question), passages, n=N)


def fusion_rang_reciproque(classements, k=60):
    """classements : listes d'identifiants, du meilleur au moins bon.
    Renvoie les identifiants triés par la somme des 1 / (k + rang), le rang commençant à 1."""
    # TODO(tp5-rrf)
    raise NotImplementedError("TODO(tp5-rrf)")


def chercheur_hybride(passages, rechercher):
    bm25 = classement_bm25(passages)
    par_texte = {p.page_content: p for p in passages}

    def chercher(question):
        classements = [[d.page_content for d, _ in rechercher(question)],
                       [d.page_content for d in bm25(question)]]
        return [(par_texte[t], 0.0) for t in fusion_rang_reciproque(classements)]

    return chercher


def principal():
    p = parseur(__doc__)
    p.add_argument("--recall", action="store_true", help="tableau avant et après l'hybride")
    p.add_argument("--index-de-secours", action="store_true")
    a = p.parse_args()
    passages, rechercher = chargeur(a.index_de_secours)
    avant = resultats(rechercher)
    apres = resultats(chercheur_hybride(passages, rechercher))
    print("k | vectoriel | hybride")
    for k in (1, 4, 8):
        print(f"{k} | {recall_at_k(avant, k)[0]:.0%} | {recall_at_k(apres, k)[0]:.0%}")
    for k in (1, 4):
        v, h = set(recall_at_k(avant, k)[1]), set(recall_at_k(apres, k)[1])
        for q in sorted(v - h):
            print(f"à k = {k}, trouvée grâce à l'hybride : {q}")
        for q in sorted(h - v):
            print(f"à k = {k}, perdue avec l'hybride : {q}")


if __name__ == "__main__":
    lancer(principal)
