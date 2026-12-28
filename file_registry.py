
class FileRegistry:
    """
    Registre de fichiers fictifs conservés uniquement en mémoire.
    Aucun fichier réel n'est manipulé.
    """

    def __init__(self):
        self.files = {
            "F01": {
                "name": "archive_opale_613.txt",
                "status": "disponible"
            },
            "F02": {
                "name": "document_bleu_284.txt",
                "status": "disponible"
            },
            "F03": {
                "name": "rapport_lunaire_731.txt",
                "status": "disponible"
            }
        }

    def block_file(self, file_id):
        """Simule le blocage d'un fichier fictif."""

        if file_id not in self.files:
            return False, "Identifiant inconnu"

        if self.files[file_id]["status"] == "bloqué":
            return False, "Fichier déjà bloqué"

        self.files[file_id]["status"] = "bloqué"
        return True, "Fichier bloqué avec succès"

    def restore_file(self, file_id):
        """Restaure un fichier fictif."""

        if file_id not in self.files:
            return False, "Identifiant inconnu"

        if self.files[file_id]["status"] == "disponible":
            return False, "Fichier déjà disponible"

        self.files[file_id]["status"] = "disponible"
        return True, "Fichier restauré avec succès"

    def count_files(self):
        """Compte les fichiers selon leur état."""

        available = sum(
            1 for file in self.files.values()
            if file["status"] == "disponible"
        )

        blocked = sum(
            1 for file in self.files.values()
            if file["status"] == "bloqué"
        )

        return available, blocked

    def display_files(self):
        """Affiche l'état des fichiers fictifs."""

        print("\n========== REGISTRE DES FICHIERS ==========")

        for file_id, file in self.files.items():
            print(
                f"{file_id} | {file['name']} | "
                f"État : {file['status']}"
            )

        available, blocked = self.count_files()

        print("-------------------------------------------")
        print(f"Disponibles : {available}")
        print(f"Bloqués : {blocked}")
