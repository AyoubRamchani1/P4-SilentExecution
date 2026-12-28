
def calculator():
    """Calculatrice simple avec les opérations de base."""

    print("\n========== CALCULATRICE ==========")
    print("1. Addition (+)")
    print("2. Soustraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("0. Retour au menu principal")

    while True:
        choice = input("\nChoisissez une opération : ")

        if choice == "0":
            print("Retour au menu principal.")
            break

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

            elif choice == "4":
                if num2 == 0:
                    print("Erreur : division par zéro impossible.")
                    continue

                result = num1 / num2
                operation = "/"

            print(f"Résultat : {num1} {operation} {num2} = {result}")

        except ValueError:
            print("Erreur : veuillez saisir des nombres valides.")
