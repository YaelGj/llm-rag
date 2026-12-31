"""TP1, étapes 2 à 5 : premier appel, temperature, tokens, question interne."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import get_chat_model, lancer, parseur

QUESTION = "Explique en une phrase ce qu'est un ticket de support."
QUESTION_VARIABLE = "Propose un nom pour la salle de réunion de GrandArome. Réponds par le nom seul."
TEXTE_FR = "Bonjour, je n'arrive plus à me connecter au réseau de l'entreprise depuis ce matin."
TEXTE_EN = "Hello, I have not been able to connect to the company network since this morning."


def appeler(provider, question, temperature=0.0, seed=42):
    """Renvoie (texte de la réponse, durée en secondes)."""
    # TODO(tp1-appel) : obtenez le modèle avec get_chat_model(provider, temperature, seed),
    # appelez-le sur la question avec .invoke, et renvoyez le texte (.content) et la durée.
    raise NotImplementedError("TODO(tp1-appel)")


def reponses_distinctes(provider, temperature):
    """Renvoie l'ensemble (set) des réponses différentes obtenues en 5 appels."""
    # TODO(tp1-temperature) : faites 5 appels à QUESTION_VARIABLE avec cette temperature, sans seed
    # (seed=None), et renvoyez l'ensemble des réponses (sans les espaces de début et de fin).
    raise NotImplementedError("TODO(tp1-temperature)")


def compter_tokens(provider, texte):
    """Renvoie le nombre de tokens d'entrée comptés par le moteur."""
    # TODO(tp1-tokens) : appelez le modèle sur le texte et lisez usage_metadata["input_tokens"].
    raise NotImplementedError("TODO(tp1-tokens)")


def principal():
    p = parseur(__doc__)
    p.add_argument("--temperature", action="store_true", help="étape 3")
    p.add_argument("--tokens", action="store_true", help="étape 4")
    p.add_argument("--question", help="étape 5 : une question de votre choix")
    a = p.parse_args()
    if a.temperature:
        for t in (0.0, 1.2):
            distinctes = reponses_distinctes(a.provider, t)
            print(f"temperature {t} : {len(distinctes)} réponse(s) distincte(s) sur 5")
            for r in sorted(distinctes):
                print(f"  - {r}")
    elif a.tokens:
        # Le nombre comprend les tokens de mise en forme ajoutés autour du message.
        print(f"français : {compter_tokens(a.provider, TEXTE_FR)} tokens d'entrée")
        print(f"anglais  : {compter_tokens(a.provider, TEXTE_EN)} tokens d'entrée")
    else:
        question = a.question or QUESTION
        texte, duree = appeler(a.provider, question)
        print(f"Question : {question}\nRéponse ({a.provider}, {duree:.1f} s) : {texte}")


if __name__ == "__main__":
    lancer(principal)
