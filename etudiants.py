# ==========================================
# MODULE : GESTION DES ETUDIANTS
# ==========================================

# Partie 4 : Tuple des filières
FILIERES = ("GELO", "SRT", "DevWeb")

# Partie 5 : Liste des étudiants
etudiants = []


# Fonction pour ajouter un étudiant
def ajouter_etudiant():

    print("\n===== AJOUTER UN ETUDIANT =====")

    matricule = input("Matricule : ").strip().upper()

    # Vérifier si le matricule existe déjà
    if matricule == "":
        print("Le matricule est obligatoire.")
        return

    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            print("Ce matricule existe déjà.")
            return

    nom = input("Nom : ").strip().upper()
    prenom = input("Prénom : ").strip().title()

    # Vérification de l'âge
    try:
        age = int(input("Age : "))
    except ValueError:
        print("L'âge doit être un nombre entier.")
        return

    if age < 16:
        print("L'étudiant doit avoir au moins 16 ans.")
        return

    # Vérification de la filière
    filiere = input("Filière (GELO, SRT, DevWeb) : ").strip()

    if filiere.lower() == "devweb":
        filiere = "DevWeb"
    else:
        filiere = filiere.upper()

    if filiere not in FILIERES:
        print("Filière invalide.")
        return

    # Partie 3 : Dictionnaire
    etudiant = {
        "matricule": matricule,
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "filiere": filiere,
        "notes": None,
        "moyenne": None
    }

    # Ajouter dans la liste
    etudiants.append(etudiant)

    print("Etudiant enregistré avec succès !")


# Fonction pour afficher les étudiants
def afficher_etudiants():

    print("\n===== LISTE DES ETUDIANTS =====")

    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
        return

    for indice, etudiant in enumerate(etudiants):

        print("\nIndice :", indice)
        print("Matricule :", etudiant["matricule"])
        print("Nom :", etudiant["nom"])
        print("Prénom :", etudiant["prenom"])
        print("Age :", etudiant["age"])
        print("Filière :", etudiant["filiere"])


# Fonction pour rechercher un étudiant
def rechercher_etudiant():

    matricule = input("Matricule à rechercher : ").strip().upper()

    for etudiant in etudiants:

        if etudiant["matricule"] == matricule:

            print("\nEtudiant trouvé !")
            print(etudiant)

            return etudiant

    print("Etudiant introuvable.")
    return None


# Fonction pour afficher par indice
def afficher_par_indice():

    try:
        indice = int(input("Entrez l'indice : "))
        print(etudiants[indice])

    except ValueError:
        print("Veuillez saisir un nombre entier.")

    except IndexError:
        print("Indice inexistant.")


# Vérifier si un étudiant appartient à la liste
def verifier_appartenance():

    matricule = input("Matricule à vérifier : ").strip().upper()

    for etudiant in etudiants:

        if etudiant["matricule"] == matricule:
            print("Cet étudiant appartient à la liste.")
            return

    print("Cet étudiant n'appartient pas à la liste.")


# Trier les étudiants par nom
def trier_etudiants():

    etudiants.sort(key=lambda e: e["nom"])

    print("Etudiants triés par ordre alphabétique.")


# Afficher les filières
def afficher_filieres():

    print("\n===== FILIERES DISPONIBLES =====")

    for filiere in FILIERES:
        print(filiere)

    print("Nombre de filières :", len(FILIERES))