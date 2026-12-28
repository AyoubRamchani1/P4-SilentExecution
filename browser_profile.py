
import json
from pathlib import Path


def get_browser_profile(scenario=1):
    """
    Charge un profil navigateur fictif depuis un fichier JSON.
    Aucune donnée réelle du navigateur n'est consultée.
    """

    scenario_file = Path(__file__).parent / "scenarios" / f"scenario_{scenario}.json"

    if not scenario_file.exists():
        raise ValueError(f"Scénario {scenario} introuvable.")

    with open(scenario_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    profile = {}

    for category, count in data["profile"].items():
        profile[category] = [
            {
                "id": f"{category.upper()}_{i + 1:03d}",
                "value": f"donnee_fictive_{i + 1}"
            }
            for i in range(count)
        ]

    return profile


def display_profile_summary(profile):
    """Affiche les catégories présentes et le nombre d'entrées."""

    print("\n========== PROFIL NAVIGATEUR FICTIF ==========")

    total = 0

    for category, entries in profile.items():
        count = len(entries)
        total += count
        print(f"{category.capitalize()} : {count} entrée(s)")

    print("----------------------------------------------")
    print(f"Total : {total} entrée(s)")
