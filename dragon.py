"""Affiche un dragon qui parle (cowsay)."""
import sys

import cowsay

MESSAGE_PAR_DEFAUT = "Bonjour 3iL !"


def construire_message(texte):
    """Nettoie le texte ; un texte vide donne le message par défaut."""
    if texte is None or not texte.strip():
        return MESSAGE_PAR_DEFAUT
    return texte.strip()


def dessiner(texte=None):
    """Renvoie le dessin du dragon avec son message."""
    return cowsay.get_output_string("dragon", construire_message(texte))


def main(arguments):
    """Point d'entrée : python dragon.py Mon message"""
    print(dessiner(" ".join(arguments)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
