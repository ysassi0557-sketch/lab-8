import csv
from datetime import datetime


class BatchProcessor:
    def __init__(self, csv_path, log_path="journal.log"):
        self.csv_path = csv_path
        self.log_path = log_path
        self.csv_file = None
        self.log_file = None
        self.reader = None

    def _ecrire_log(self, message):
        # Ecriture securisee d'une ligne horodatee dans le fichier journal
        if self.log_file and not self.log_file.closed:
            horodatage = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            try:
                self.log_file.write(f"[{horodatage}] {message}\n")
                self.log_file.flush()
            except OSError as e:
                print(f"[ERREUR ECRITURE LOG] {e}")

    def __enter__(self):
        # Ouverture du fichier journal en mode ajout
        try:
            self.log_file = open(self.log_path, "a", encoding="utf-8")
        except OSError as e:
            print(f"[ERREUR] Impossible d'ouvrir le fichier log '{self.log_path}' : {e}")
            raise

        self._ecrire_log(f"DEBUT du traitement pour '{self.csv_path}'")

        # Ouverture du fichier CSV en mode lecture
        try:
            self.csv_file = open(self.csv_path, "r", encoding="utf-8", newline="")
            self.reader = csv.reader(self.csv_file, delimiter=";")
        except (OSError, csv.Error) as e:
            self._ecrire_log(f"ERREUR d'ouverture/lecture du CSV '{self.csv_path}' : {e}")
            # Fermeture propre du fichier log si l'ouverture du CSV echoue
            self.log_file.close()
            raise

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Journalisation de l'eventuelle exception survenue pendant le traitement
        if exc_type is not None:
            self._ecrire_log(f"EXCEPTION capturee : {exc_type.__name__} - {exc_val}")

        self._ecrire_log(f"FIN du traitement pour '{self.csv_path}'")

        # Fermeture garantie des deux fichiers
        if self.csv_file and not self.csv_file.closed:
            try:
                self.csv_file.close()
            except OSError as e:
                print(f"[ERREUR FERMETURE CSV] {e}")

        if self.log_file and not self.log_file.closed:
            try:
                self.log_file.close()
            except OSError as e:
                print(f"[ERREUR FERMETURE LOG] {e}")

        # Retourner False laisse l'exception se propager apres le nettoyage
        return False

    def traiter_lignes(self):
        # Parcours et traitement simule de chaque ligne du CSV
        try:
            for numero, ligne in enumerate(self.reader, start=1):
                if not ligne:
                    continue
                operation = ligne[0].strip()
                if not operation:
                    continue
                if operation.upper() == "ERREUR":
                    raise RuntimeError(f"Erreur simulee a la ligne {numero}")

                # Traitement simule (affichage + transformation en majuscules)
                resultat = operation.upper()
                print(f"Ligne {numero} traitee : {operation} -> {resultat}")
                self._ecrire_log(f"Ligne {numero} OK : {operation} -> {resultat}")
        except csv.Error as e:
            self._ecrire_log(f"ERREUR CSV pendant la lecture : {e}")
            raise


def creer_csv_exemple(chemin="operations.csv"):
    # Cree un fichier CSV de test avec une ligne normale et une ligne normale
    with open(chemin, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(["calcul_tva"])
        writer.writerow(["export_rapport"])
        writer.writerow(["envoi_notification"])


if __name__ == "__main__":
    fichier_csv = "operations.csv"
    creer_csv_exemple(fichier_csv)

    print("--- Test 1 : Traitement normal ---")
    with BatchProcessor(fichier_csv) as processor:
        processor.traiter_lignes()

    print("\n--- Test 2 : Simulation d'une exception en cours de traitement ---")
    with open(fichier_csv, "a", encoding="utf-8", newline="") as f:
        csv.writer(f, delimiter=";").writerow(["ERREUR"])

    try:
        with BatchProcessor(fichier_csv) as processor:
            processor.traiter_lignes()
    except RuntimeError as e:
        print(f"Exception capturee dans le programme principal : {e}")
