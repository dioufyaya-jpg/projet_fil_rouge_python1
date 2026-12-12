# ==========================================
# MODULE : STATISTIQUES DE LA CLASSE
# ==========================================

from etudiants import etudiants
from notes import SEUIL_ADMISSION


# Fonction pour afficher les statistiques
def statistiques_classe():

    print("\n===== STATISTIQUES DE LA CLASSE =====")

    # Nombre total d'étudiants
    nombre_total = len(etudiants)

    # Étudiants ayant des notes
    etudiants_evalues = []

    for etudiant in etudiants:

        if etudiant["moyenne"] is not None:

            etudiants_evalues.append(etudiant)

    # Séparer les admis et les ajournés
    admis = []
    ajournes = []

    for etudiant in etudiants_evalues:

        if etudiant["moyenne"] >= SEUIL_ADMISSION:
            admis.append(etudiant)

        else:
            ajournes.append(etudiant)

    print("Nombre d'étudiants :", nombre_total)

    print("Etudiants évalués :", len(etudiants_evalues))

    print("Etudiants admis :", len(admis))

    print("Etudiants ajournés :", len(ajournes))

    # Vérifier s'il existe des moyennes
    if len(etudiants_evalues) == 0:

        print("Aucune moyenne disponible.")
        return

    # Récupérer les moyennes
    moyennes = []

    for etudiant in etudiants_evalues:

        moyennes.append(etudiant["moyenne"])

    # Moyenne de la classe
    moyenne_classe = sum(moyennes) / len(moyennes)

    print("\nMoyenne de la classe :", round(moyenne_classe, 2))

    # Meilleure moyenne
    print("Meilleure moyenne :", round(max(moyennes), 2))

    # Plus faible moyenne
    print("Plus faible moyenne :", round(min(moyennes), 2))

    # Étudiants ayant une moyenne supérieure ou égale à 15
    print("\nEtudiants ayant une moyenne >= 15 :")

    trouve = False

    for etudiant in etudiants_evalues:

        if etudiant["moyenne"] >= 15:

            print(
                etudiant["prenom"],
                etudiant["nom"],
                ":",
                round(etudiant["moyenne"], 2)
            )

            trouve = True

    if not trouve:
        print("Aucun étudiant.")

    print("=" * 40)
    