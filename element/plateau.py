from element.pioche import Pioche
from enums.direction_enum import DirectionEnum
from element.joueur import Joueur
from librairie.graphique.graphique_interface import GraphiqueInterface
from utils.Utils import Utils


class PlateauJeu:
    def __init__(self, graphique: GraphiqueInterface, fenetre, canvas, type: str, largeur: int,
                 hauteur: int, top_margin: int, left_margin: int, taille_piste: int):
        self.graphique = graphique
        self.fenetre_plateau = fenetre
        self.canvas = canvas
        self.type = type

        if canvas is not None:
            self.create_piste(largeur, hauteur, top_margin, left_margin, taille_piste)

    def create_piste(self, largeur: int, hauteur: int, top_margin: int, left_margin: int, taille_piste: int) -> None:
        # Largeur d'une case
        largeur_case = largeur

        # Hauteur d'une case
        hauteur_case = hauteur

        # On ajoute un peu de margin pour que la piste ne soit pas coller en haut
        # Du coup sur y2 on doit faire top_margin + la valeur de la fin du rectangle.
        top_margin = top_margin

        # Marge à gauche du canvas
        # On va faire l'addition dans x1 et x2 pour décaler à droite
        left_margin = left_margin

        # Création des cases de la piste
        for i in range(taille_piste):

            x1 = left_margin + i * largeur_case
            y1 = top_margin
            x2 = left_margin + (i + 1) * largeur_case
            y2 = top_margin + hauteur_case
            if self.type == "piste":
                if i == 0 or i == 22:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill="black", outline="black", tags="case")
                    self.canvas.create_text((x1 + x2) // 2, (y1 + y2) // 2, text=str(i + 1), font=("Helvetica", 10))
                else:
                    self.canvas.create_rectangle(x1, y1, x2, y2, fill="white", outline="black", tags="case")
                    self.canvas.create_text((x1 + x2) // 2, (y1 + y2) // 2, text=str(i + 1), font=("Helvetica", 10))
            else:
                self.canvas.create_rectangle(x1, y1, x2, y2, fill="white", outline="black", tags="case")
                self.canvas.create_text((x1 + x2) // 2, (y1 + y2) // 2, text=str(i + 1), font=("Helvetica", 10))

    def avancer(self, joueur: Joueur, num_carte: int, adversaire_position: int) -> bool:
        """
        Avance le joueur selon la carte joué et pioche.

        -----------------------------------------------------------

        Args:
            joueur (Joueur) : l'instance de la classe Joueur
            num_carte (int) : le numéro de la carte
            adversaire_position : la position de l'adversaire

        Return:
            True : si le joueur a pu avancer sinon False.

        """

        # On regarde si le joueur n'est pas celui de droite,
        # car on va utiliser l'id 1 comme gauche et 2 comme droite
        # et du coup leur avancer ne sera pas pareil.
        if joueur.direction == DirectionEnum.GAUCHE:
            nouvelle_position = joueur.position_sur_le_plateau - num_carte

            # On vérifie si le joueur peut avancer sans sortir du plateau et qu'il ne va pas depacer l'autre joueur
            if nouvelle_position >= 0 and nouvelle_position >= adversaire_position:
                print("On est rentré dans la fonction avancer")
                joueur.deplacer_joueur(nouvelle_position)
                joueur.defausser_carte([num_carte])
                return True
            else:
                return False
        else:
            nouvelle_position = joueur.position_sur_le_plateau + num_carte

            # On vérifie si le joueur peut avancer sans sortir du plateau et qu'il ne va pas depacer l'autre joueur
            if nouvelle_position < 23 and nouvelle_position <= adversaire_position:
                print("On est rentré dans la fonction avancer")
                joueur.deplacer_joueur(nouvelle_position)
                joueur.defausser_carte([num_carte])
                return True
            else:
                return False

    def reculer(self, player: Joueur, num_carte: int) -> bool:
        """
        Recule le joueur selon la carte joué et pioche.

        -----------------------------------------------------------

        Args:
            player (Joueur) : l'instance de la classe Joueur
            num_carte (int) : le numéro de la carte

        Return:
            True : si le joueur a pu reculer sinon False.

        """

        if player.direction == DirectionEnum.GAUCHE:
            nouvelle_position = player.position_sur_le_plateau + num_carte

            # On vérifie si le joueur peut reculer sans sortir du plateau
            if nouvelle_position < 22:
                player.deplacer_joueur(nouvelle_position)
                player.defausser_carte([num_carte])
                return True
            else:
                print(f"Vous ne pouvez pas reculer jusqu'a la case {nouvelle_position}")
                return False
        else:
            nouvelle_position = player.position_sur_le_plateau - num_carte
            # On vérifie si le joueur peut reculer sans sortir du plateau
            if nouvelle_position > 0:
                player.deplacer_joueur(nouvelle_position)
                player.defausser_carte([num_carte])
                return True
            else:
                print(f"Vous ne pouvez pas reculer jusqu'a la case {nouvelle_position}")
                return False

    def is_attaque_possible(self, player: Joueur, position_adversaire: int) -> bool:
        carte_attaque_possible = abs(player.position_sur_le_plateau - position_adversaire)
        print(carte_attaque_possible)
        for card in player.cartes:
            if carte_attaque_possible == card.num:
                return True

        return False

    def peut_avancer_et_attaquer(self, position_joueur, nombre_de_deplacement_joue, position_adversaire):
        distance_entre_joueur = abs(position_joueur - position_adversaire)
        if nombre_de_deplacement_joue == distance_entre_joueur:
            return True
        else:
            return False

    def attaquer(self, player: Joueur, num_carte: int, position_adversaire: int) -> bool:
        # On vérifie si une attaque est possible si oui on fait l'attaque
        if self.is_attaque_possible(player, position_adversaire):
            self.avancer(player, num_carte, position_adversaire)
            return True
        else:
            print("l'attaque n'est pas possible ")
            return False

    def is_defend_possible(self, adversaire: Joueur, num_carte: list) -> bool:
        u = Utils()
        return u.verifie_list_contenant_element([card.num for card in adversaire.cartes], num_carte)

    def defend(self, adversaire: Joueur, num_cartes: list) -> bool:
        if self.is_defend_possible(adversaire, num_cartes):
            print(f"{adversaire.prenom} se défend avec la même carte.")

            adversaire.defausser_carte(num_cartes)
            return True
        else:
            print(f"{adversaire.prenom} n'a pas la carte {num_cartes} en main.")
            return False

    def get_card_possible(self, player: Joueur, position_adversaire) -> list:
        carte_attaque_possible = []
        card_to_add = abs(player.position_sur_le_plateau - position_adversaire)
        for card in player.cartes:
            if card_to_add == card.num:
                carte_attaque_possible.append(card)
        return carte_attaque_possible

