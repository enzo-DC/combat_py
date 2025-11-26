

import sys
import time


def afficher_lettre_par_lettre(texte: str, delai: float = 0.03):

    for lettre in texte:
        sys.stdout.write(lettre)
        sys.stdout.flush()
        time.sleep(delai)
    print()  
