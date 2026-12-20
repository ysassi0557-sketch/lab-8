from contextlib import contextmanager
from pathlib import Path
from datetime import datetime


@contextmanager
def temp_file(nom_fichier="temp.txt"):
    path = Path(nom_fichier)
    print(f"[LOG {datetime.now():%H:%M:%S}] Creation de {path}")
    f = path.open("w", encoding="utf-8")
    try:
        # Cede la ressource au bloc with
        yield f
    except Exception as e:
        print(f"[ERREUR] Probleme dans le bloc with : {e}")
        raise
    finally:
        # Nettoyage execute dans tous les cas
        f.close()
        if path.exists():
            path.unlink()
        print(f"[LOG {datetime.now():%H:%M:%S}] Fermeture et suppression de {path}")


if __name__ == "__main__":
    with temp_file() as f:
        f.write("Autre test\n")