
from browser_profile import get_browser_profile, display_profile_summary
from file_registry import FileRegistry
from event_logger import EventLogger


class SilentExecutionSimulator:

    def __init__(self):
        self.registry = FileRegistry()
        self.logger = EventLogger()

    def show_counters(self, title):
        available, blocked = self.registry.count_files()

        print(f"\n========== {title} ==========")
        print(f"Fichiers disponibles : {available}")
        print(f"Fichiers bloqués : {blocked}")

    def run_simulation(self, scenario=1):
        print(f"\n========== SIMULATION SCÉNARIO {scenario} ==========")

        profile = get_browser_profile(scenario)
        display_profile_summary(profile)

        # Lecture simulée et journalisation du nombre d'entrées.
        for category, entries in profile.items():
            count = len(entries)

            self.logger.log(
                "LECTURE SIMULÉE",
                category,
                f"{count} élément(s) fictif(s) traité(s)"
            )

        self.show_counters("ÉTAT INITIAL")
        self.registry.display_files()

        # Blocage des fichiers fictifs.
        for file_id in ["F01", "F02"]:
            success, message = self.registry.block_file(file_id)
            self.logger.log("BLOCAGE", file_id, message)

        self.show_counters("APRÈS BLOCAGE")
        self.registry.display_files()

        # Restauration des fichiers fictifs.
        for file_id in ["F01", "F02"]:
            success, message = self.registry.restore_file(file_id)
            self.logger.log("RESTAURATION", file_id, message)

        self.show_counters("APRÈS RESTAURATION")
        self.registry.display_files()

        self.logger.display_logs()
        self.logger.save_logs()

    def run_validation_scenario(self):
        print("\n========== TEST STRICT DE VALIDATION ==========")

        # Registre temporaire contenant un seul fichier fictif.
        self.registry = FileRegistry()
        self.registry.files = {
            "F01": {
                "name": "archive_opale_613.txt",
                "status": "disponible"
            }
        }

        self.show_counters("ÉTAT INITIAL")
        self.registry.display_files()

        # Première tentative de blocage.
        success, message = self.registry.block_file("F01")
        print(f"\nPremière tentative : {message}")
        self.logger.log("BLOCAGE", "F01", message)

        self.show_counters("APRÈS PREMIÈRE TENTATIVE")

        # Deuxième tentative sur le même fichier.
        success, message = self.registry.block_file("F01")
        print(f"\nDeuxième tentative : {message}")
        self.logger.log("BLOCAGE", "F01", message)

        self.show_counters("APRÈS DEUXIÈME TENTATIVE")

        # Restauration.
        success, message = self.registry.restore_file("F01")
        print(f"\nRestauration : {message}")
        self.logger.log("RESTAURATION", "F01", message)

        self.show_counters("ÉTAT FINAL")
        self.registry.display_files()

        self.logger.display_logs()
        self.logger.save_logs()
