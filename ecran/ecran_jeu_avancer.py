from librairie.graphique.graphique_interface import GraphiqueInterface
from utils.Utils import Utils
from ecran.dialog import Dialog
from ecran.ecran_jeu_classique import ViewGameClassique
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran


class EcranGameAvancer(ViewGameClassique):

    def __init__(self, graphique: GraphiqueInterface, gestionnaire_etat_ecran: GestionnaireEtatEcran) -> None:
        """
        Avance le joueur actif selon la/les carte(s) choisis.

        ----------------------------------------------------------
        Args:
            graphique (GraphiqueInterface) : l'instance de GraphiqueInterface
            gestionnaire_etat_ecran (GestionnaireEtatEcran) : l'instance de GestionnaireEtatEcran
        """
        super().__init__(graphique, gestionnaire_etat_ecran)

    def action_avancer(self) -> None:
        """
        Avance le joueur actif selon la/les carte(s) choisis.

        ----------------------------------------------------------

        """
        message = f"Choisissez une/des carte(s) parmi celles-ci :"
        title = "Choix de la carte"
        # On utilise l'instance de notre class dialog pour ouvrir le dialog permettant la saisie des cartes pour
        # avancer
        dialog = Dialog(self.graphique, self.fenetre_plateau_jeu, title, message, self.joueur_actif.cartes, True)

        # On attend que la fenêtre se ferme
        self.fenetre_plateau_jeu.wait_window(dialog.get_fenetre())
        cartes_saisies = dialog.get_saisis()

        # Si la saisie est correcte
        if cartes_saisies:

            # Class utilitaire qui contient la fonction pour verifier si list2 appartient à list1
            u = Utils()
            # On vérifie si le numéro saisi est bien dans la liste
            # des cartes du joueur.
            if u.verifie_list_contenant_element([card.num for card in self.joueur_actif.cartes], cartes_saisies):
                adversaire_position = self.get_autre_player().position_sur_le_plateau
                # S'il a saisi plusieurs cartes
                if len(cartes_saisies) > 1:
                    nombre_total_cartes_joues = 0
                    # On calcule les cartes totales jouées
                    for i in cartes_saisies:
                        nombre_total_cartes_joues = nombre_total_cartes_joues + i
                    peut_avancer_et_attaquer = self.plateau.peut_avancer_et_attaquer(self.joueur_actif.
                                                                                     position_sur_le_plateau,
                                                                                     nombre_total_cartes_joues,
                                                                                     adversaire_position)
                    if peut_avancer_et_attaquer:
                        # On fait avancer le joueur jusqu'à l'avant-dernière carte puis on fait une attaque
                        # avec la dernière carte
                        for i in range(len(cartes_saisies)-1):
                            self.plateau.avancer(self.joueur_actif, cartes_saisies[i], adversaire_position)
                            cartes_saisies.remove(cartes_saisies[i])
                    else:
                        self.action_avancer()
                        return

                # On vérifie si la carte jouée est une carte d'attaque
                if self.plateau.is_attaque_possible(self.joueur_actif, adversaire_position):
                    cartes_attaque_possible = self.plateau.get_card_possible(self.joueur_actif, adversaire_position)
                    u = Utils()
                    print("potentiellement une attaque", cartes_attaque_possible, "carte d'attaque", cartes_saisies)

                    if u.verifie_list_contenant_element([card.num for card in cartes_attaque_possible], cartes_saisies):
                        print("Attaque confirmer")
                        # Vérifie et joue la parade si possible et renvoie True si parade effectue False sinon
                        parade = self.verifier_et_lancer_parade(cartes_saisies)

                # on va déplacer le joueur sur le plateau s'il n'y a pas eu de parade et on met à jour l'affichage
                if self.plateau.avancer(self.joueur_actif, cartes_saisies[0], adversaire_position):
                    self.joueur_actif.pioche_carte(self.pioche)
                    self.actualiser_pioche()
                    self.actualiser_piste()
                    self.passer_joueur_suivant()
                    self.actualiser_button()
