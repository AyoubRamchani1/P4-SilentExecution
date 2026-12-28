
from datetime import datetime
from pathlib import Path


class EventLogger:

    def __init__(self):
        self.events = []
        self.saved_count = 0

    def log(self, action, file_id, result):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        self.events.append({
            "timestamp": timestamp,
            "action": action,
            "file_id": file_id,
            "result": result
        })

    def display_logs(self):
        print("\n========== JOURNAL DES ÉVÉNEMENTS ==========")

        if not self.events:
            print("Aucun événement enregistré.")
            return

        for event in self.events:
            print(
                f"[{event['timestamp']}] "
                f"Action : {event['action']} | "
                f"ID : {event['file_id']} | "
                f"Résultat : {event['result']}"
            )

    def save_logs(self):
        log_directory = Path(__file__).parent / "logs"
        log_directory.mkdir(exist_ok=True)

        log_file = log_directory / "journal.txt"
        new_events = self.events[self.saved_count:]

        if not new_events:
            print("Aucun nouvel événement à sauvegarder.")
            return

        with log_file.open("a", encoding="utf-8") as file:
            for event in new_events:
                file.write(
                    f"[{event['timestamp']}] "
                    f"Action : {event['action']} | "
                    f"ID : {event['file_id']} | "
                    f"Résultat : {event['result']}\n"
                )

        self.saved_count = len(self.events)

        print(f"Journal sauvegardé dans : {log_file}")
