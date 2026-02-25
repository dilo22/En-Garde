from librairie.graphique.graphique_interface import GraphiqueInterface
from utils.Utils import Utils
from ecran.dialog import Dialog
from ecran.ecran_jeu_basic import EcranGameBasic
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran


class ViewGameClassique(EcranGameBasic):

    def __init__(self, graphique: GraphiqueInterface, gestionnaire_etat_ecran: GestionnaireEtatEcran) -> None:
        """
        Initialise la classe ViewPlateau.
        ----------------------------------------------------------

        Args:
            graphique (GraphiqueInterface) : l'instance de la classe Graphique
            gestionnaire_etat_ecran (GestionnaireEtatEcran) : l'instance de la classe GestionnaireEtatEcran

        """
        super().__init__(graphique, gestionnaire_etat_ecran)

    def action_avancer(self) -> None:
        """
        Avance le joueur actif selon la/les carte(s) choisis.

        ----------------------------------------------------------

        """
        message = f"Choisissez une/des carte(s) parmi celles-ci :"
        title = "Choix de la carte"
        # On ouvre une dialog qui permet la saisie pour demander la carte qu'on va jouer
        # On demande à l'utilisateur de choisir une carte.
        dialog = Dialog(self.graphique, self.fenetre_plateau_jeu, title, message, self.joueur_actif.cartes, True)

        # On attend que la fenêtre se ferme
        self.fenetre_plateau_jeu.wait_window(dialog.get_fenetre())

        # On récupère la saisie
        cartes_saisies = dialog.get_saisis()

        # Si la saisie est correcte
        if cartes_saisies:
            # Class utilitaire qui contient la fonction pour verifier si list2 appartient à list1.
            u = Utils()

            # On vérifie si le numéro saisi est bien dans la liste des cartes du joueur.
            if u.verifie_list_contenant_element([card.num for card in self.joueur_actif.cartes], cartes_saisies):
                adversaire_position = self.get_autre_player().position_sur_le_plateau
                # On vérifie si la taille de la saisie est sup à 1.
                if len(cartes_saisies) > 1:
                    carte_dep = cartes_saisies[0]
                    # On vérifie quelles pareilles
                    for num_carte in cartes_saisies:
                        if carte_dep != num_carte:
                            print("Problème sur l'avancement/attaque double")
                            self.action_avancer()
                            return
                parade = False

                # On vérifie si la carte jouée est une carte d'attaque.
                if self.plateau.is_attaque_possible(self.joueur_actif, adversaire_position):
                    cartes_attaque_possible = self.plateau.get_card_possible(self.joueur_actif, adversaire_position)
                    u = Utils()
                    print("potentiellement une attaque", cartes_attaque_possible, "carte d'attaque", cartes_saisies)
                    if u.verifie_list_contenant_element([card.num for card in cartes_attaque_possible], cartes_saisies):
                        print("Attaque confirmer")
                        # Vérifie et joue la parade si possible et renvoie True si parade effectue False sinon
                        parade = self.verifier_et_lancer_parade(cartes_saisies)

                # on va déplacer le joueur sur le plateau s'il n'y a pas eu de parade et on met à jour l'affichage
                if self.plateau.avancer(self.joueur_actif, cartes_saisies[0], adversaire_position) and not parade:
                    self.joueur_actif.pioche_carte(self.pioche)
                    self.actualiser_pioche()
                    self.actualiser_piste()
                    self.passer_joueur_suivant()
                    self.actualiser_button()

    # TODO: fix si on clique annuler qu'il n'ouvre pas le dialog

    def action_attaquer(self) -> None:
        message = f"Choisissez une/des carte(s) parmi celles-ci :"
        title = "Choix de la carte"
        carte_attaque_possible = self.plateau.get_card_possible(self.joueur_actif,
                                                                self.get_autre_player().position_sur_le_plateau)
        # On ouvre une dialog qui permet la saisie pour demander la carte qu'on va jouer
        # On demande à l'utilisateur de choisir une carte.
        dialog = Dialog(self.graphique, self.fenetre_plateau_jeu, title, message, carte_attaque_possible, True)

        # On attend que la fenêtre se ferme
        self.fenetre_plateau_jeu.wait_window(dialog.get_fenetre())

        cartes_saisies = dialog.get_saisis()
        # Si la saisie est correcte
        if cartes_saisies:
            # Class utilitaire qui contient la fonction pour verifier si list2 appartient à list1

            u = Utils()

            if u.verifie_list_contenant_element([card.num for card in self.joueur_actif.cartes], cartes_saisies):
                adversaire_position = self.get_autre_player().position_sur_le_plateau
                if len(cartes_saisies) > 1:
                    carte_dep = cartes_saisies[0]
                    for num_carte in cartes_saisies:
                        if carte_dep != num_carte:
                            print("Problème sur l'avancement/attaque double")
                            self.action_attaquer()
                            return

                # On vérifie si la carte jouée est une carte d'attaque
                parade = False
                if self.plateau.is_attaque_possible(self.joueur_actif, adversaire_position):
                    cartes_attaque_possible = self.plateau.get_card_possible(self.joueur_actif, adversaire_position)
                    u = Utils()
                    print("potentiellement une attaque", cartes_attaque_possible, "carte d'attaque", cartes_saisies)
                    if u.verifie_list_contenant_element([card.num for card in cartes_attaque_possible], cartes_saisies):

                        print("Attaque confirmer")
                        # Vérifie et joue la parade si possible et renvoie True si parade effectue False sinon
                        parade = self.verifier_et_lancer_parade(cartes_saisies)

                # On va déplacer le joueur sur le plateau s'il n'y a pas eu de parade et on met à jour l'affichage.
                if self.plateau.attaquer(self.joueur_actif, cartes_saisies[0], adversaire_position) and not parade:
                    self.joueur_actif.pioche_carte(self.pioche)
                    self.actualiser_pioche()
                    self.actualiser_piste()
                    self.passer_joueur_suivant()
                    self.actualiser_button()

    def verifier_et_lancer_parade(self, cartes_jouee: list) -> bool:
        """
        Vérifie s'il y a possibilité de parade et retourne True s'il y a eu une parade et False sinon.

        ----------------------------------------------------------

        Args:
            cartes_jouee (list): la liste des cartes jouées

        """
        # On vérifie si l'adversaire peut se défendre
        is_defence_possible = self.plateau.is_defend_possible(self.get_autre_player(), cartes_jouee)
        print("Peut se défendre ?", is_defence_possible)
        if is_defence_possible:
            # Si l'adversaire peut se défendre on ouvre une dialog lui indiquant
            # s'il veut se défendre ou accepter la défaite.
            print("Lancement de la defence")
            message = f"{self.get_autre_player().prenom}' voulez-vous vous défendre ?"
            # On lui ouvre le dialog pour qu'il choisisse s'il veut se défendre ou pas.
            dialog = Dialog(self.graphique, self.fenetre_plateau_jeu, "parade", message, None, False,
                            lambda: self.plateau.defend(self.get_autre_player(), cartes_jouee,
                                                        self.pioche))
            self.fenetre_plateau_jeu.wait_window(dialog.get_fenetre())
            print("Choix de la defense", dialog.get_is_button_valide_click())
            # Si l'adversaire accepte de se défendre on défausse sa carte et il continue son tour de jouer
            # Sinon l'adversaire perds la manche.
            if dialog.get_is_button_valide_click():
                self.actualiser_pioche()
                self.actualiser_piste()
                self.passer_joueur_suivant()
                self.actualiser_button()
            else:
                self.adversaire_refuse_la_defense = True
            return True
        else:
            return False
