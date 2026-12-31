"""TP6, étape 2 : masquer les données personnelles d'un ticket avant de l'envoyer. Aucun modèle n'est appelé."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from commun import RACINE, lancer, parseur

# étiquette -> expression régulière. L'e-mail et le téléphone sont déjà écrits.
MOTIFS = {
    "[EMAIL]": r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+",
    "[TELEPHONE]": r"\b0\d(?:[ .]?\d{2}){4}\b",  # \d{2} veut dire « deux chiffres »
    # TODO(tp6-motifs) : ajoutez [MATRICULE], pour des matricules comme GA-4021.
    
}


def anonymiser(texte):
    """Renvoie le texte où chaque donnée trouvée est remplacée par son étiquette."""
    # TODO(tp6-anonymiser) : appliquez chaque motif de MOTIFS avec re.sub(motif, étiquette, texte).
    raise NotImplementedError("TODO(tp6-anonymiser)")


def principal():
    parseur(__doc__).parse_args()
    for ticket in json.loads((RACINE / "data" / "tickets_signes.json").read_text(encoding="utf-8")):
        print(f"\nAvant : {ticket}\nAprès : {anonymiser(ticket)}")


if __name__ == "__main__":
    lancer(principal)
