import random


class Pioche:
    def __init__(self):
        """
        Initialisation de la pioche (constucteur).

        -----------------------------------------------------------

        """

        liste_cartes = []
        # On va faire une liste de 25 cartes de 5 cartes pour chaque numéro de 1 à 5.
        for i in range(1, 6):
            for j in range(5):
                liste_cartes.append(i)
        self.cartes = liste_cartes
        self.nb_cartes_restantes = len(self.cartes)
        self.melenger_carte()

    def get_initale_carte(self):
        """
        Initialise les cartes.

        -----------------------------------------------------------

        """
        cartes_initiales = []
        if len(self.cartes) < 5:
            raise Exception("Impossible d'initialisé les cartes ! ! !")
        for carte in range(5):
            cartes_initiales.append(self.cartes.pop())
        self.nb_cartes_restantes = len(self.cartes)
        return cartes_initiales

    def affiche(self):
        """
        L'affichage de la pioche.

        -----------------------------------------------------------

        """
        print(f"Pioche : {self.cartes}")
        print(f"Pioche - Cartes restantes : {self.nb_cartes_restantes}")

    def melenger_carte(self):
        """
        Melange les cartes de la pioche.

        -----------------------------------------------------------

        """
        for i in range(25):
            i = random.randint(0, 24)
            j = random.randint(0, 24)
            self.cartes[i], self.cartes[j] = self.cartes[j], self.cartes[i]
