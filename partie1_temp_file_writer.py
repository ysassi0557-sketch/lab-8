from pathlib import Path
from datetime import datetime


class TempFileWriter:
    def __init__(self, nom_fichier="temp.txt"):
        self.filepath = Path(nom_fichier)
        self.f = None

    def __enter__(self):
        # Ouverture du fichier temporaire et log
        print(f"[LOG {datetime.now():%H:%M:%S}] Ouverture de {self.filepath}")
        self.f = self.filepath.open("w", encoding="utf-8")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Fermeture et suppression garanties meme en cas d'exception
        if self.f:
            self.f.close()
        if self.filepath.exists():
            self.filepath.unlink()
        print(f"[LOG {datetime.now():%H:%M:%S}] Fermeture et suppression de {self.filepath}")

        # Si une exception s'est produite, on la logue sans la masquer
        if exc_type is not None:
            print(f"[ERREUR] Exception capturee : {exc_type.__name__} - {exc_val}")
            return False  # True permettrait d'ignorer l'exception
        return True


if __name__ == "__main__":
    with TempFileWriter() as f:
        f.write("Contenu temporaire\n")