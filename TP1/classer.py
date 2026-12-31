"""TP1 : classer les tickets du support dans un schéma Pydantic."""
import json
import statistics
import sys
import time
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import RACINE, get_chat_model, lancer, parseur

CONSIGNE = ("Tu classes les tickets du support interne de GrandArome. "
            "Catégories : IT (réseau, matériel, comptes et logiciels), RH (congés, télétravail, arrivées), "
            "Paie (bulletin, primes, notes de frais), Sécurité (message suspect, tentative de vol). "
            "Urgence : 1 = simple demande, 2 = gêne qui peut attendre, "
            "3 = travail d'une personne bloqué ou argent manquant, "
            "4 = plusieurs personnes bloquées ou risque de sécurité.")


class Ticket(BaseModel):
    """Un ticket de support classé."""
    # TODO(tp1-schema) : trois champs. categorie (IT, RH, Paie ou Sécurité, avec Literal),
    # urgence (entier de 1 à 4, avec Field) et resume (texte court).
    pass


def classifieur(provider):
    """Renvoie un modèle dont la sortie est un objet Ticket."""
    # TODO(tp1-structure) : partez de get_chat_model(provider) et imposez le schéma Ticket.
    raise NotImplementedError("TODO(tp1-structure)")


def exactitude(predictions, tickets):
    """Renvoie (exactitude de la catégorie, exactitude de l'urgence), entre 0 et 1.

    predictions : liste d'objets Ticket (None si la réponse était hors schéma).
    tickets : liste de dictionnaires de data/tickets.json, dans le même ordre."""
    # TODO(tp1-exactitude) : deux taux de réussite, calculés séparément. None compte comme faux.
    raise NotImplementedError("TODO(tp1-exactitude)")


def principal():
    p = parseur(__doc__)
    p.add_argument("--limite", type=int, help="nombre de tickets à classer (étape 6 : 3)")
    a = p.parse_args()
    tickets = json.loads((RACINE / "data" / "tickets.json").read_text(encoding="utf-8"))[:a.limite]
    modele = classifieur(a.provider)
    predictions, durees = [], []
    for t in tickets:
        debut = time.perf_counter()
        try:
            prediction = modele.invoke([("system", CONSIGNE), ("human", t["texte"])])
        except (ValidationError, ValueError) as e:  # réponse hors schéma
            print(f"Hors schéma : {str(e).splitlines()[0]}")
            prediction = None
        durees.append(time.perf_counter() - debut)
        predictions.append(prediction)
        print(f"{t['texte']}\n  -> {prediction!r}")
    if a.limite is None:
        categorie, urgence = exactitude(predictions, tickets)
        print(f"\nMoteur {a.provider} : exactitude catégorie {categorie:.0%}, "
              f"exactitude urgence {urgence:.0%}, latence médiane {statistics.median(durees):.1f} s")


if __name__ == "__main__":
    lancer(principal)
