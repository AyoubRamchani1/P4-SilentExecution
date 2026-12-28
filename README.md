
# P4 – Silent Execution Simulator

## 1. Présentation du projet

Silent Execution est un projet pédagogique de cybersécurité qui simule le comportement d'un programme malveillant dans un environnement fictif et contrôlé.

Le projet permet de visualiser des données fictives de navigateur, de simuler le blocage de fichiers et de suivre les événements dans un journal.

Il propose deux interfaces :
- Une application en ligne de commande avec Python.
- Une interface web interactive développée avec Flask.

## 2. Objectifs

- Simuler la lecture d'un profil navigateur fictif.
- Gérer un registre de fichiers simulés.
- Simuler le blocage et la restauration de fichiers.
- Détecter les tentatives répétées de blocage.
- Enregistrer les événements avec leurs dates.
- Afficher les résultats dans un tableau de bord.

## 3. Technologies utilisées

- Python
- Flask
- HTML
- CSS
- JSON
- Rich

## 4. Architecture du projet

```text
P4-SilentExecution/
│
├── app.py
├── main.py
├── simulator.py
├── calculator.py
├── browser_profile.py
├── file_registry.py
├── event_logger.py
├── requirements.txt
├── README.md
│
├── scenarios/
│   ├── scenario_1.json
│   └── scenario_2.json
│
├── templates/
│   └── index.html
│
└── logs/
    └── journal.txt
```

## 5. Fonctionnalités

### Calculatrice
- Addition
- Soustraction
- Multiplication
- Division
- Gestion de la division par zéro

### Simulation des profils navigateur
Deux scénarios fictifs sont disponibles :

**Scénario 1 :**
- 2 identifiants
- 3 cookies
- 2 éléments d'historique
- Total : 7 éléments fictifs

**Scénario 2 :**
- 1 identifiant
- 1 élément d'historique
- Aucun cookie
- Total : 2 éléments fictifs

### Gestion des fichiers
- Affichage des fichiers fictifs.
- Blocage des fichiers.
- Restauration des fichiers.
- Vérification de leur état.

### Journalisation
Chaque événement contient :
- Une date et une heure.
- Une action.
- Un identifiant fictif.
- Un résultat.

### Tableau de bord web
L'interface Flask permet de :
- Consulter les statistiques.
- Lancer les simulations.
- Visualiser le registre des fichiers.
- Consulter le journal des événements.
- Utiliser la calculatrice.

## 6. Installation

Cloner ou télécharger le projet, puis ouvrir son dossier dans un terminal.

Créer un environnement virtuel :

```bash
python -m venv venv
```

Activer l'environnement sous Windows PowerShell :

```powershell
.\venv\Scripts\Activate.ps1
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

## 7. Exécution

### Version console

```bash
python main.py
```

### Version web

```bash
python app.py
```

Ouvrir ensuite dans le navigateur :

```text
http://127.0.0.1:5000
```

## 8. Tests réalisés

- Vérification des opérations de la calculatrice.
- Vérification de la division par zéro.
- Exécution du scénario 1.
- Exécution du scénario 2.
- Vérification du blocage des fichiers.
- Vérification de la restauration.
- Vérification des doubles tentatives de blocage.
- Vérification de la journalisation.
- Vérification de l'interface web.

## 9. Sécurité et limites

Ce projet est exclusivement pédagogique.

Toutes les données de navigateur et tous les fichiers manipulés sont fictifs et gérés en mémoire.

L'application ne collecte aucune donnée réelle de navigateur et ne modifie aucun fichier personnel.

Il s'agit d'une simulation destinée à comprendre certains mécanismes de cybersécurité et de journalisation des incidents.

## 10. Conclusion

Silent Execution permet de comprendre, à travers une simulation contrôlée, le fonctionnement de certaines opérations associées aux incidents de cybersécurité.

Le projet combine Python, Flask et une interface web pour présenter les simulations, gérer les états des fichiers fictifs et assurer la traçabilité des événements.
