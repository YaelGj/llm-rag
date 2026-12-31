"""TP4 : la chaîne RAG qui cite ses sources."""
import json
import re
import statistics
import sys
import time
from pathlib import Path

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel, RunnablePassthrough

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import PHRASE_DE_REFUS, RACINE, get_chat_model, lancer, parseur
from TP3.indexer import charger_index

K = 4

# TODO(tp4-prompt-rag) : les trois règles (répondre avec les passages seulement, citer la fiche entre
# crochets, écrire la phrase de refus exacte sinon). Gardez {passages_colles} : la chaîne y colle les passages.
PROMPT_RAG = "{passages_colles}"


def formater(passages):
    return "\n\n".join(f"[{d.metadata['source']}]\n{d.page_content}" for d in passages)


def construire_chaine(llm, index):
    """Renvoie une chaîne : question -> {"passages": ..., "question": ..., "reponse": ...}."""
    # TODO(tp4-chaine) : assemblez quatre pièces.
    # 1. Le retriever, qui cherche les passages : index.as_retriever(search_kwargs={"k": K})
    # 2. La recherche : RunnableParallel, avec les champs passages et question
    # 3. Le prompt : ChatPromptTemplate.from_messages([("system", PROMPT_RAG), ("human", "{question}")])
    # 4. La réponse : un dictionnaire | prompt | llm | StrOutputParser(), ajouté à la recherche par .assign(reponse=...)
    # Le dictionnaire remplit passages_colles, avec formater, et question.
    raise NotImplementedError("TODO(tp4-chaine)")


def sources(passages):
    return list(dict.fromkeys(d.metadata["source"] for d in passages))


def fiches_citees(reponse):
    return re.findall(r"\[(\w+\.md)\]", reponse)


def jouer(chaine):
    """Les 10 premières questions d'évaluation et les 3 premières questions pièges."""
    lire = lambda nom: json.loads((RACINE / "data" / nom).read_text(encoding="utf-8"))
    questions = [(q["question"], q["source_attendue"]) for q in lire("evaluation.json")[:10]]
    questions += [(q, None) for q in lire("hors_corpus.json")[:3]]
    bilan = {"bonne fiche remontée": 0, "bonne source citée": 0, "refus corrects": 0}
    durees = []
    for question, attendue in questions:
        debut = time.perf_counter()
        r = chaine.invoke(question)
        durees.append(time.perf_counter() - debut)
        citees = fiches_citees(r["reponse"])
        if attendue:
            bilan["bonne fiche remontée"] += attendue in sources(r["passages"])
            bilan["bonne source citée"] += attendue in citees
        else:
            bilan["refus corrects"] += PHRASE_DE_REFUS.lower() in r["reponse"].lower()
        inventees = set(citees) - set(sources(r["passages"]))
        print(f"\n{question}\n  {r['reponse'].strip()}")
        if inventees:
            print(f"  Fiche citée mais absente des passages : {', '.join(inventees)}")
    print(f"\nBonne fiche remontée : {bilan['bonne fiche remontée']}/10, "
          f"bonne source citée : {bilan['bonne source citée']}/10, "
          f"refus corrects : {bilan['refus corrects']}/3, "
          f"latence médiane : {statistics.median(durees):.1f} s")
    return bilan


def principal():
    p = parseur(__doc__)
    p.add_argument("question", nargs="?", default="Combien de jours de télétravail par semaine au maximum ?")
    p.add_argument("--jeu", action="store_true", help="étape 3 : les 13 questions du jeu")
    a = p.parse_args()
    chaine = construire_chaine(get_chat_model(a.provider), charger_index())
    if a.jeu:
        print(f"Moteur {a.provider}")
        jouer(chaine)
    else:
        r = chaine.invoke(a.question)
        print(f"{r['reponse'].strip()}\n\nSources remontées : {', '.join(sources(r['passages']))}")


if __name__ == "__main__":
    lancer(principal)
