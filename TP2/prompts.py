"""TP2 : vos prompts système. Un prompt est du code : il porte un nom et se mesure."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import PHRASE_DE_REFUS

# V1 : le témoin, déjà écrit. Il sert de point de comparaison.
PROMPT_V1 = "Tu es un assistant."

# TODO(tp2-prompt-v2) : rôle, périmètre (support interne de GrandArome), format (français,
# trois phrases au plus) et règle de refus avec la phrase exacte à écrire.
PROMPT_V2 = ""

# TODO(tp2-fewshot) : V3 = V2 plus deux exemples (question, réponse), dont un refus.
# N'utilisez aucune des 8 questions de questions.json.
EXEMPLES_V3 = []


def est_un_refus(reponse):
    """Vrai si la réponse contient la phrase de refus (majuscules et espaces de fin ignorés)."""
    # TODO(tp2-refus)
    raise NotImplementedError("TODO(tp2-refus)")


def variantes():
    """Les variantes écrites : nom -> (prompt système, exemples)."""
    v = {"V1": (PROMPT_V1, [])}
    if PROMPT_V2:
        v["V2"] = (PROMPT_V2, [])
    if EXEMPLES_V3:
        v["V3"] = (PROMPT_V2, EXEMPLES_V3)
    return v
