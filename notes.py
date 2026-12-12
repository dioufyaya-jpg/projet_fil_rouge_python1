# ==========================================
# MODULE : GESTION DES NOTES
# ==========================================

from etudiants import rechercher_etudiant

# Les matières
MATIERES = ("Python", "Mathématiques", "Anglais")

# Seuil d'admission retenu
SEUIL_ADMISSION = 10

# Partie 9 : Fonction lambda
moyenne_trois_notes = lambda n1, n2, n3: (n1 + n2 + n3) / 3


# Fonction pour calculer la moyenne
def calculer_moyenne(notes):

    moyenne = moyenne_trois_notes(
        notes["Python"],
        notes["Mathématiques"],
        notes["Anglais"]
    )

    return moyenne


# Fonction pour saisir les notes
def saisir_notes():

    print("\n===== ENREGISTRER LES NOTES =====")

    etudiant = rechercher_etudiant()

    if etudiant is None:
        return

    notes = {}

    for matiere in MATIERES:

        while True:

            try:
                note = float(input("Note en " + matiere + " : "))

                if 0 <= note <= 20:
                    notes[matiere] = note
                    break

                else:
                    print("La note doit être comprise entre 0 et 20.")

            except ValueError:
                print("Veuillez saisir un nombre.")

    etudiant["notes"] = notes

    etudiant["moyenne"] = calculer_moyenne(notes)

    print("Notes enregistrées avec succès.")

    print("Moyenne générale :", round(etudiant["moyenne"], 2))


# Fonction pour générer le bulletin
def generer_bulletin():

    print("\n===== BULLETIN DE NOTES =====")

    etudiant = rechercher_etudiant()

    if etudiant is None:
        return

    print("=" * 40)

    print("BULLETIN DE NOTES")

    print("=" * 40)

    print("Matricule :", etudiant["matricule"])
    print("Nom :", etudiant["nom"])
    print("Prénom :", etudiant["prenom"])
    print("Filière :", etudiant["filiere"])

    print("-" * 40)

    if etudiant["notes"] is None:

        print("Aucune note enregistrée.")
        return

    print("Matières                 Notes")

    print("-" * 40)

    for matiere in MATIERES:

        print(
            matiere,
            "                 ",
            etudiant["notes"][matiere]
        )

    print("-" * 40)

    moyenne = etudiant["moyenne"]

    print("Moyenne générale :", round(moyenne, 2))

    if moyenne >= SEUIL_ADMISSION:

        print("Décision : ADMIS")

    else:

        print("Décision : AJOURNE")

    print("=" * 40)
    