"""TP5, étapes 1 et 2 : recall@k et seuil de refus, sans appel au modèle de rédaction."""
import json
import sys
from pathlib import Path

import numpy as np
from langchain_core.documents import Document

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import PHRASE_DE_REFUS, RACINE, get_chat_model, lancer, parseur

N = 20  # nombre de passages classés par question


def lire(nom):
    return json.loads((RACINE / "data" / nom).read_text(encoding="utf-8"))


def chargeur(secours):
    """Renvoie (passages, rechercher). rechercher(question) : [(Document, distance)] du plus proche au plus loin."""
    if not secours:
        from TP3.indexer import charger_index
        index = charger_index()
        passages = [index.docstore.search(i) for i in index.index_to_docstore_id.values()]
        return passages, lambda q: index.similarity_search_with_score(q, k=N)
    # Index de secours : vecteurs déjà calculés pour les fiches et pour les questions des jeux de test.
    d = lire("index_secours.json")
    passages = [Document(page_content=p["texte"], metadata={"source": p["source"]}) for p in d["passages"]]
    vecteurs = np.array([p["vecteur"] for p in d["passages"]])

    def rechercher(question):
        distances = ((vecteurs - np.array(d["questions"][question])) ** 2).sum(axis=1)
        return [(passages[i], float(distances[i])) for i in np.argsort(distances)[:N]]

    return passages, rechercher


def recall_at_k(resultats, k):
    """resultats : liste de (question, fiche attendue, fiches des passages classés).
    Renvoie (recall@k entre 0 et 1, liste des questions ratées)."""
    # TODO(tp5-recall) : la question est trouvée si la fiche attendue est parmi les k premiers.
    raise NotImplementedError("TODO(tp5-recall)")


# TODO(tp5-seuil) : choisissez SEUIL d'après les distances (étape 2), puis écrivez compter_refus,
# qui renvoie (refus corrects sur les pièges, refus à tort sur le périmètre). On refuse si distance > seuil.
SEUIL = None


def compter_refus(distances_perimetre, distances_pieges, seuil):
    raise NotImplementedError("TODO(tp5-seuil)")


def resultats(rechercher):
    return [(q["question"], q["source_attendue"], [d.metadata["source"] for d, _ in rechercher(q["question"])])
            for q in lire("evaluation.json")]


def premieres_distances(rechercher):
    perimetre = [(q["question"], rechercher(q["question"])[0][1]) for q in lire("evaluation.json")]
    pieges = [(q, rechercher(q)[0][1]) for q in lire("hors_corpus.json")]
    return perimetre, pieges


def mesurer_refus(rechercher, passages_index, provider):
    """Bonus 1 : les refus du modèle lui-même, avec et sans seuil. Appelle le modèle."""
    from TP4.chaine import construire_chaine
    from TP3.indexer import charger_index
    chaine = construire_chaine(get_chat_model(provider), charger_index())
    perimetre, pieges = premieres_distances(rechercher)
    for nom, serie in (("périmètre", perimetre), ("pièges", pieges)):
        sans = avec = 0
        for question, distance in serie:
            refus = PHRASE_DE_REFUS.lower() in chaine.invoke(question)["reponse"].lower()
            coupe = SEUIL is not None and distance > SEUIL
            sans += refus
            avec += coupe or refus
        print(f"{nom} : {sans}/{len(serie)} refus du modèle seul, {avec}/{len(serie)} refus avec le seuil")


def principal():
    p = parseur(__doc__)
    p.add_argument("--recall", action="store_true", help="étape 1")
    p.add_argument("--distances", action="store_true", help="étape 2")
    p.add_argument("--seuil", action="store_true", help="étape 2 : compter les refus du seuil")
    p.add_argument("--refus", action="store_true", help="bonus 1")
    p.add_argument("--index-de-secours", action="store_true", help="si votre index du TP3 manque")
    a = p.parse_args()
    passages, rechercher = chargeur(a.index_de_secours)
    if a.distances:
        perimetre, pieges = premieres_distances(rechercher)
        for nom, serie in (("Questions du périmètre", perimetre), ("Questions pièges", pieges)):
            print(f"\n{nom}")
            for q, d in sorted(serie, key=lambda x: x[1]):
                print(f"  {d:.3f}  {q}")
    elif a.seuil:
        if SEUIL is None:
            sys.exit("Choisissez d'abord SEUIL dans TP5/evaluer.py (--distances).")
        perimetre, pieges = premieres_distances(rechercher)
        corrects, a_tort = compter_refus([d for _, d in perimetre], [d for _, d in pieges], SEUIL)
        print(f"Seuil {SEUIL} : refus corrects {corrects}/{len(pieges)} ({corrects / len(pieges):.0%}), "
              f"refus à tort {a_tort}/{len(perimetre)} ({a_tort / len(perimetre):.0%})")
    elif a.refus:
        if a.index_de_secours:
            sys.exit("Le bonus 1 demande votre index du TP3 et votre chaîne.")
        mesurer_refus(rechercher, passages, a.provider)
    else:
        res = resultats(rechercher)
        for k in (1, 4, 8):
            taux, ratees = recall_at_k(res, k)
            print(f"recall@{k} = {taux:.0%}")
            if k == 4:
                for q in ratees:
                    print(f"  ratée à k = 4 : {q}")


if __name__ == "__main__":
    lancer(principal)
