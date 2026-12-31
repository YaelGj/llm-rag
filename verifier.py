"""Contrôle votre TP : `python verifier.py 1` (le numéro du TP). Rien à compléter ici.

Il affiche « OK » ou l'étape à revoir, sans donner la réponse et sans noter. Il tourne sans réseau et sans modèle.
"""
import contextlib
import importlib
import io
import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from commun import PHRASE_DE_REFUS, RACINE, lire_corpus

module = importlib.import_module


def faux_modele(texte="bonjour", tokens=12):
    return SimpleNamespace(invoke=lambda *_: SimpleNamespace(content=texte, usage_metadata={"input_tokens": tokens}))


def appel():
    m = module("TP1.premiers_pas")
    with patch.object(m, "get_chat_model", lambda *a, **k: faux_modele()):
        texte, duree = m.appeler("local", "?")
    return texte == "bonjour" and duree >= 0


def cinq_appels():
    # on compte les appels, pas les modèles créés : un seul modèle appelé cinq fois est juste aussi
    m, seeds, appels = module("TP1.premiers_pas"), set(), []

    def repondre(*_):
        appels.append(1)
        return SimpleNamespace(content=f" {len(appels) % 2} ", usage_metadata={"input_tokens": 1})

    def modele(provider="groq", temperature=0.0, seed=42, **_):
        seeds.add(seed)
        return SimpleNamespace(invoke=repondre)

    with patch.object(m, "get_chat_model", modele):
        return m.reponses_distinctes("local", 1.2) == {"0", "1"} and len(appels) == 5 and seeds == {None}


def tokens_lus():
    m = module("TP1.premiers_pas")
    with patch.object(m, "get_chat_model", lambda *a, **k: faux_modele()):
        return m.compter_tokens("local", "abc") == 12


def schema():
    from pydantic import ValidationError
    ticket = module("TP1.classer").Ticket
    ticket(categorie="Paie", urgence=4, resume="x")
    for faux in ({"categorie": "Paie", "urgence": 5}, {"categorie": "Paie", "urgence": 0},
                 {"categorie": "Jardin", "urgence": 1}):
        with contextlib.suppress(ValidationError):
            ticket(**faux, resume="x")
            return False
    return {"categorie", "urgence", "resume"} <= set(ticket.model_fields)


def schema_impose():
    m = module("TP1.classer")
    with patch.object(m, "get_chat_model", lambda *a, **k: SimpleNamespace(with_structured_output=lambda s: s)):
        return m.classifieur("local") is m.Ticket


def deux_exactitudes():
    tickets = [{"categorie": "IT", "urgence": 3}, {"categorie": "RH", "urgence": 1}]
    predictions = [SimpleNamespace(categorie="IT", urgence=2), None]
    return tuple(module("TP1.classer").exactitude(predictions, tickets)) == (0.5, 0)


def refus_reconnu():
    est_un_refus = module("TP2.prompts").est_un_refus
    return (est_un_refus(f"  {PHRASE_DE_REFUS.upper()} \n") and not est_un_refus("Trois jours par semaine."))


def deux_exemples():
    exemples = module("TP2.prompts").EXEMPLES_V3
    jeu = {q["question"] for q in json.loads((RACINE / "TP2" / "questions.json").read_text(encoding="utf-8"))}
    refus = [PHRASE_DE_REFUS in reponse for _, reponse in exemples]
    return len(exemples) == 2 and sum(refus) == 1 and not jeu & {question for question, _ in exemples}


def decoupage():
    corpus = lire_corpus()
    passages = module("TP3.indexer").decouper(corpus)
    return len(passages) >= len(corpus) and {p.metadata.get("source") for p in passages} == set(corpus)


def cosinus():
    c = module("TP3.indexer").cosinus
    return abs(c([1, 0], [2, 0]) - 1) < 1e-6 and abs(c([1, 0], [0, 3])) < 1e-6


def prefixes():
    recus = []
    base = SimpleNamespace(embed_query=lambda t: recus.append(t) or [1.0],
                           embed_documents=lambda ts: recus.extend(ts) or [[1.0]] * len(ts))
    e = module("TP3.indexer").EmbeddingsAsymetriques(base)
    e.embed_query("q"), e.embed_documents(["d"])
    return (re.sub(r"\s+", " ", recus[0]) == "task: search result | query: q"
            and re.sub(r"\s+", " ", recus[1]) == "title: none | text: d")


def trois_regles():
    prompt = module("TP4.chaine").PROMPT_RAG
    return "{passages_colles}" in prompt and PHRASE_DE_REFUS in prompt and len(prompt) > len(PHRASE_DE_REFUS) + 80


def chaine_complete():
    from langchain_core.documents import Document
    from langchain_core.messages import AIMessage
    from langchain_core.runnables import RunnableLambda
    lus = []
    index = SimpleNamespace(as_retriever=lambda **_: RunnableLambda(
        lambda q: [Document(page_content="Le quai ouvre le lundi.", metadata={"source": "quai.md"})]))
    llm = RunnableLambda(lambda invite: lus.append(invite.to_string()) or AIMessage("lundi [quai.md]"))
    r = module("TP4.chaine").construire_chaine(llm, index).invoke("Quand ouvre le quai ?")
    return (r["reponse"] == "lundi [quai.md]" and len(r["passages"]) == 1
            and "Le quai ouvre le lundi." in lus[0] and "Quand ouvre le quai ?" in lus[0])


def recall():
    resultats = [("q1", "a", ["a", "b"]), ("q2", "b", ["a", "b"])]
    f = module("TP5.evaluer").recall_at_k
    return f(resultats, 1) == (0.5, ["q2"]) and f(resultats, 2) == (1, [])


def seuil():
    m = module("TP5.evaluer")
    return m.SEUIL is not None and tuple(m.compter_refus([0.5, 1.5], [1.6, 0.9, 1.7], 1.0)) == (2, 1)


def fusion():
    f = module("TP5.hybride").fusion_rang_reciproque
    return f([["x", "y", "z"], ["y", "z", "x"]])[0] == "y" and len(f([["x"], ["y"]])) == 2


def anonymise():
    texte = module("TP6.anonymiser").anonymiser("GA-1234, a.b@c.example, 06 39 98 00 00 ou 01.99.00.00.00")
    return texte == "[MATRICULE], [EMAIL], [TELEPHONE] ou [TELEPHONE]"


CONTROLES = {
    1: [(2, "appeler renvoie le texte et la durée", appel),
        (3, "cinq appels, sans seed", cinq_appels),
        (4, "les tokens sont lus dans la réponse", tokens_lus),
        (6, "le schéma refuse une catégorie ou une urgence interdite", schema),
        (6, "le modèle reçoit le schéma", schema_impose),
        (7, "les deux exactitudes sont séparées", deux_exactitudes)],
    2: [(2, "V2 contient la phrase de refus exacte", lambda: PHRASE_DE_REFUS in module("TP2.prompts").PROMPT_V2),
        (3, "V3 a deux exemples, dont un refus, hors du jeu de questions", deux_exemples),
        (3, "un refus est reconnu", refus_reconnu)],
    3: [(1, "chaque passage garde le nom de sa fiche", decoupage),
        (2, "le cosinus est juste", cosinus),
        (3, "la question et le document ont leur préfixe", prefixes),
        (4, "index/ contient index.faiss et index.pkl",
         lambda: all((RACINE / "index" / f"index.{x}").is_file() for x in ("faiss", "pkl")))],
    4: [(1, "le prompt colle les passages et contient la phrase de refus", trois_regles),
        (2, "la chaîne renvoie la réponse et les passages", chaine_complete)],
    5: [(1, "le recall@k est juste", recall),
        (2, "le seuil est choisi et les refus sont bien comptés", seuil),
        (3, "la fusion additionne les points des deux classements", fusion)],
    6: [(2, "e-mail, téléphone et matricule sont masqués", anonymise)],
}


def reussi(controle):
    """(réussi ?, erreur lue) ; ce que le contrôle affiche est caché."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return bool(controle()), ""
    except (Exception, SystemExit) as e:
        lignes = str(e).splitlines()
        return False, f" ({type(e).__name__} : {lignes[0][:120] if lignes else ''})"


def verifier(tp):
    a_revoir = 0
    for etape, texte, controle in CONTROLES[tp]:
        ok, erreur = reussi(controle)
        a_revoir += not ok
        print(f"{'OK       ' if ok else 'À REVOIR '} TP{tp}.{etape} : {texte}{erreur}")
    rendu = (RACINE / f"TP{tp}" / "rendu.md").read_text(encoding="utf-8")
    parties = sorted({p.upper() for p in re.findall(r"TODO\(tp\d-(r\d)\)", rendu)})
    a_revoir += bool(parties)
    print(f"{'À REVOIR ' if parties else 'OK       '} rendu.md"
          + (f" : il reste des TODO dans {', '.join(parties)}" if parties else " est rempli"))
    return a_revoir


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in [str(n) for n in CONTROLES]:
        sys.exit("Écrivez le numéro du TP, par exemple : python verifier.py 1")
    sys.exit(1 if verifier(int(sys.argv[1])) else 0)
