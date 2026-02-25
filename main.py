from librairie.graphique.graphique_interface_tk import GraphiqueInterfaceTk
from ecran.ecran_jeu_avancer import EcranGameAvancer
from ecran.ecran_jeu_classique import ViewGameClassique
from ecran.ecran_menu import EcranMenu
from ecran.ecran_niveau import EcranSelectionNiveau
from ecran.ecran_connexion import EcranLogin
from ecran.ecran_jeu_basic import EcranGameBasic
from enums.ecran_etat_enum import EcranEtat
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran
from theme import Theme
from ecran.ecran_regle import ReglesJeu

if __name__ == "__main__":
    # Initialisation de l'interface graphique
    graphic = GraphiqueInterfaceTk()

    # Initialisation du gestionnaire d'états d'écran
    gestionnaire_etat_ecran = GestionnaireEtatEcran()

    # Création et ajout des différents écrans au gestionnaire d'états d'écran
    menu_principale = EcranMenu(graphic, gestionnaire_etat_ecran)
    gestionnaire_etat_ecran.ajouter_ecran(EcranEtat.MENU, menu_principale)

    view_niveau = EcranSelectionNiveau(graphic, gestionnaire_etat_ecran)
    gestionnaire_etat_ecran.ajouter_ecran(EcranEtat.SELECTION_NIVEAU, view_niveau)

    view_login = EcranLogin(graphic, gestionnaire_etat_ecran)
    gestionnaire_etat_ecran.ajouter_ecran(EcranEtat.LOGIN, view_login)

    view_game = EcranGameBasic(graphic, gestionnaire_etat_ecran)
    gestionnaire_etat_ecran.ajouter_ecran(EcranEtat.PLATEAU_JEU, view_game)

    view_game_classique = ViewGameClassique(graphic, gestionnaire_etat_ecran)
    gestionnaire_etat_ecran.ajouter_ecran(EcranEtat.PLATEAU_JEU_CLASSIQUE, view_game_classique)

    view_game_avancer = EcranGameAvancer(graphic, gestionnaire_etat_ecran)
    gestionnaire_etat_ecran.ajouter_ecran(EcranEtat.PLATEAU_JEU_AVANCER, view_game_avancer)

    view_regle = ReglesJeu(graphic, gestionnaire_etat_ecran)
    gestionnaire_etat_ecran.ajouter_ecran(EcranEtat.REFLE_JEU, view_regle)

    # Affichage de l'état actuel du gestionnaire d'états d'écran
    gestionnaire_etat_ecran.afficher_etat()
