from contextlib import ExitStack
from datetime import datetime


def ecrire_plusieurs_fichiers(paths, contenu="test\n"):
    with ExitStack() as stack:
        print(f"[LOG {datetime.now():%H:%M:%S}] Ouverture de {len(paths)} fichiers")
        # Enregistre chaque fichier dans la pile pour fermeture automatique
        files = [
            stack.enter_context(open(p, "w", encoding="utf-8"))
            for p in paths
        ]
        for f in files:
            f.write(contenu)
        print(f"[LOG {datetime.now():%H:%M:%S}] Ecriture terminee, fermeture en cours...")


if __name__ == "__main__":
    paths = ["a.txt", "b.txt", "c.txt"]
    ecrire_plusieurs_fichiers(paths)