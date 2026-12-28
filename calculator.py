
def calculator(simulator=None):
    """Calculatrice avec lancement des simulations Silent Execution."""

    print("\n========== CALCULATRICE ==========")
    print("1. Addition (+)")
    print("2. Soustraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Lancer une simulation Silent Execution")
    print("0. Retour au menu principal")

    while True:
        choice = input("\nChoisissez une opération : ")

        if choice == "0":
            print("Retour au menu principal.")
            break

        if choice == "5":
            if simulator is None:
                print("Erreur : simulateur indisponible.")
                continue

            print("\n========== CHOIX DU SCÉNARIO ==========")
            print("1. Scénario 1 : Profil complet")
            print("2. Scénario 2 : Profil sans cookies")

            scenario = input("Choisissez un scénario (1 ou 2) : ")

            if scenario == "1":
                simulator.run_simulation(1)
            elif scenario == "2":
                simulator.run_simulation(2)
            else:
                print("Choix de scénario invalide.")

            continue

        if choice not in ["1", "2", "3", "4"]:
            print("Choix invalide. Réessayez.")
            continue

        try:
            num1 = float(input("Premier nombre : "))
            num2 = float(input("Deuxième nombre : "))

            if choice == "1":
                result = num1 + num2
                operation = "+"

            elif choice == "2":
                result = num1 - num2
                operation = "-"

            elif choice == "3":
                result = num1 * num2
                operation = "*"

            else:
                if num2 == 0:
                    print("Erreur : division par zéro impossible.")
                    continue

                result = num1 / num2
                operation = "/"

            print(f"Résultat : {num1} {operation} {num2} = {result}")

        except ValueError:
            print("Erreur : veuillez saisir des nombres valides.")
