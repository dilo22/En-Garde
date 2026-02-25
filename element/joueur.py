from element.carte import Carte
from enums.direction_enum import DirectionEnum


class Joueur:

    def __init__(self, direction: DirectionEnum, nom: str, prenom: str, position_sur_le_plateau: int, cartes: list):
        self.direction = direction
        """
        Initialise la classe joueur (constructeur).

        ----------------------------------------------------------

        Args:
            direction (DirectionEnum): le sens du player.
            nom (string) : le nom du joueur.
            prenom (string) : le prenom du joueur.
            position (int) : le position du joueur.
            cartes (liste) : les cartes du joueur.

        Return :
            Joueur : Retourne le joueur initialisé.
        """
        self.nom = nom
        self.prenom = prenom
        self.score = 0
        self.manche = 0
        self.position_sur_le_plateau = position_sur_le_plateau
        self.pv = 1
        self.cartes = self.init_cartes(cartes)
        self.manche_gagnee = 0

    # def add_cards(self, cartes: list):
    #    self.cartes = self.init_cartes(cartes)

    def init_cartes(self, list_cartes):
        cartes = [Carte(num=i) for i in list_cartes]
        return cartes

    def pioche_carte(self, pioche):
        """
        Pioche une carte dans la pioche et l'ajoute à la main du joueur.

        -----------------------------------------------------------

        Args:
            pioche (Pioche): la Pioche.

        """

        # Tant que la pioche n'est pas vide ou que le joueur n'a pas 5 cartes il pioche
        while pioche.nb_cartes_restantes != 0 and len(self.cartes) < 5:
            # Pioche une carte au hasard de la pioche
            num_carte_piochee = pioche.cartes.pop()

            # On transforme le numéro pioché en carte
            carte = Carte(num_carte_piochee)
            # Ajoute la carte à la main du joueur
            self.cartes.append(carte)

            pioche.nb_cartes_restantes = len(pioche.cartes)
            print(f"{self.prenom} a pioché la carte {carte.num} :)")
        if pioche.nb_cartes_restantes == 0:
            print("La pioche est vide")
        if len(self.cartes) == 5:
            print("le joueur à terminer de piocher")

    def defausser_carte(self, cartes: list):
        card_a_supprimer = []
        index_card_a_supprimer = []
        # on vérifie si les cartes à défausser appartiennent aux joueurs et on les ajoute
        # dans la liste card_a_supprimer qui contient les objets carte correspondant aux numéros des cartes
        for num_carte in cartes:
            for card in self.cartes:
                if card.num == num_carte and self.cartes.index(card) not in index_card_a_supprimer:
                    card_a_supprimer.append(card)
                    index_card_a_supprimer.append(self.cartes.index(card))
                    break

        print("nombre de carte à supprimer ", len(card_a_supprimer), "les cartes ",
              [card.num for card in card_a_supprimer], "cartes joueur ", [card.num for card in self.cartes])
        for card in card_a_supprimer:
            print("suppression de la carte ", card.num)
            if len(card_a_supprimer) != 0:
                if card in self.cartes:
                    self.cartes.remove(card)
                else:
                    print("cartes non trouvé", card.num, [card.num for card in self.cartes])
        if len(card_a_supprimer) == 0:
            print("Aucune carte ne correspond")

    def deplacer_joueur(self, position):
        self.position_sur_le_plateau = position

    def peut_avancer(self, position_adversaire):
        if self.direction == DirectionEnum.DROITE:
            for carte in self.cartes:
                nouvelle_position = self.position_sur_le_plateau + carte.num
                # On vérifie si le joueur a au moins une carte pour avancer sans sortir du plateau
                # et qu'il ne va pas dépasser l'autre joueur.
                if nouvelle_position < 23 and nouvelle_position <= position_adversaire:
                    return True
        else:
            for carte in self.cartes:
                nouvelle_position = self.position_sur_le_plateau - carte.num
                # On vérifie si le joueur peut avancer sans sortir du plateau et qu'il ne va pas dépasser l'autre joueur
                if nouvelle_position >= 0 and nouvelle_position >= position_adversaire:
                    return True
        return False

    def peut_reculer(self):
        if self.direction == DirectionEnum.DROITE:
            for carte in self.cartes:
                nouvelle_position = self.position_sur_le_plateau - carte.num
                if nouvelle_position > 0:
                    return True
        else:
            for carte in self.cartes:
                nouvelle_position = self.position_sur_le_plateau + carte.num
                if nouvelle_position < 22:
                    return True
        return False

    def affiche(self):
        """
        L'affichage du joueur.

        -----------------------------------------------------------

        """
        print(f"Joueur N: {self.direction.value}")
        print(f"Nom: {self.nom}")
        print(f"Prenom: {self.prenom}")
        print(f"score : {self.score}")
        print(f"Je suis à la position : {self.position_sur_le_plateau}")
        print(f"point de vie : {self.pv}")
        print(f"Voici mes cartes : {self.cartes}")
