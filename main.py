# ==========================================
# PROJET FIL ROUGE PYTHON
# GESTION DES ETUDIANTS
# ==========================================

# Importation du menu
from menu import afficher_menu

# Importation des fonctions des étudiants
from etudiants import (
    ajouter_etudiant,
    afficher_etudiants,
    rechercher_etudiant,
    afficher_filieres,
    afficher_par_indice,
    verifier_appartenance,
    trier_etudiants
)

# Importation des fonctions des notes
from notes import (
    saisir_notes,
    generer_bulletin
)

# Importation des statistiques
from statistiques import statistiques_classe


# Fonction principale
def main():

    while True:

        # Afficher le menu
        afficher_menu()

        choix = input("Votre choix : ").strip()

        # Ajouter un étudiant
        if choix == "1":

            ajouter_etudiant()

        # Afficher les étudiants
        elif choix == "2":

            afficher_etudiants()

        # Rechercher un étudiant
        elif choix == "3":

            rechercher_etudiant()

        # Enregistrer les notes
        elif choix == "4":

            saisir_notes()

        # Afficher le bulletin
        elif choix == "5":

            generer_bulletin()

        # Afficher les statistiques
        elif choix == "6":

            statistiques_classe()

        # Afficher les filières
        elif choix == "7":

            afficher_filieres()

        # Afficher par indice
        elif choix == "8":

            afficher_par_indice()

        # Vérifier l'appartenance
        elif choix == "9":

            verifier_appartenance()

        # Trier les étudiants
        elif choix == "10":

            trier_etudiants()

        # Quitter le programme
        elif choix == "0":

            print("Merci d'avoir utilisé notre application.")

            break

        else:

            print("Choix invalide. Réessayez.")


# Lancement du programme

if __name__ == "__main__":

    main()
