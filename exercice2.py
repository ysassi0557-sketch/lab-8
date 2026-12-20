from contextlib import ExitStack
from datetime import datetime


class LoggerMixin:
    # Extension 1 : mixin pour generer automatiquement un timestamp dans les logs
    def log_message(self, message, fichier_log=None):
        ligne = f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {message}"
        print(ligne)
        if fichier_log is not None:
            fichier_log.write(ligne + "\n")


class ConnectionManager(LoggerMixin):
    # Partie 1 : gestionnaire de contexte simulant une connexion a un service
    def __init__(self, service_name, fichier_log=None):
        self.service_name = service_name
        self.fichier_log = fichier_log

    def __enter__(self):
        self.log_message(f"Connexion a {self.service_name} etablie.", self.fichier_log)
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.log_message(f"Deconnexion de {self.service_name}.", self.fichier_log)
        if exc_type is not None:
            self.log_message(
                f"Erreur detectee sur {self.service_name} : {exc_type.__name__} - {exc_value}",
                self.fichier_log
            )
        # Retourner False permet de laisser l'exception se propager
        return False


def partie2_composition_exitstack():
    print("--- Partie 2 : Composition avec ExitStack et fichier log ---")
    with ExitStack() as stack:
        log = stack.enter_context(open("log.txt", "a", encoding="utf-8"))
        conn = stack.enter_context(ConnectionManager("Serveur X", fichier_log=log))
        log.write(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] Tache effectuee sur {conn.service_name}\n")


def partie3_simulation_erreur():
    print("\n--- Partie 3 : Simulation d'erreur ---")
    try:
        with ExitStack() as stack:
            log = stack.enter_context(open("log.txt", "a", encoding="utf-8"))
            conn = stack.enter_context(ConnectionManager("Base Y", fichier_log=log))
            raise RuntimeError("Erreur de traitement")
    except RuntimeError as e:
        print(f"Exception capturee dans le programme principal : {e}")


def extension_plusieurs_connexions():
    print("\n--- Extension : Plusieurs connexions simultanement ---")
    services = ["API Paiement", "Serveur Cache", "Base Analytics"]
    with ExitStack() as stack:
        log = stack.enter_context(open("log.txt", "a", encoding="utf-8"))
        connexions = [
            stack.enter_context(ConnectionManager(nom, fichier_log=log))
            for nom in services
        ]
        for conn in connexions:
            conn.log_message(f"Operation terminee sur {conn.service_name}", log)


if __name__ == "__main__":
    partie2_composition_exitstack()
    partie3_simulation_erreur()
    extension_plusieurs_connexions()