import tkinter as tk
from librairie.graphique.graphique_interface import GraphiqueInterface
from utils.Utils import Utils


class Dialog:
    def __init__(self, graphic: GraphiqueInterface, fenetre, titre: str, msg: str, cartes: list = None,
                 afficher_saisi: bool = None, action_valider=None, action_annuler=None):

        self.graphique = graphic
        self.sous_fenetre = self.graphique.creer_sous_fentre(fenetre)
        self.sous_fenetre.title(titre)
        self.sous_fenetre.geometry("400x210")
        self.message = msg
        self.cartes = cartes
        self.afficher_saisi = afficher_saisi
        self.entre = None
        self.cartes_saisies = []
        self.command_valider = action_valider
        self.command_annuler = action_annuler
        self.is_button_valide_click = False
        self.initialiser_interface()

    def initialiser_interface(self) -> None:
        """
        Initialise l'interface de la fenêtre.

        ----------------------------------------------------------

        """
        cadre = self.graphique.creer_frame(self.sous_fenetre)
        cadre.pack(fill="both", expand=True)

        frame_top = self.graphique.creer_frame(cadre)
        frame_top.pack(side="top")

        # Frame pour les cartes
        frame_middle = self.graphique.creer_frame(cadre)
        frame_middle.pack(side="top", pady=5)

        frame_images = self.graphique.creer_frame(frame_middle)
        frame_images.pack(side="top")

        label_message = self.graphique.creer_widget(frame_top, text=self.message, font=("Verdana", 10))
        label_message.pack(side="top")

        # si on a ajouté des cartes, on les affiche
        if self.cartes:
            list_images = []

            # On crée les images et on les affiche
            for i in range(len(self.cartes)):
                img = self.graphique.creer_image(self.cartes[i].image_path, width=50, height=100)
                list_images.append(img)
                label_images = self.graphique.creer_widget(frame_images, image=list_images[i])
                label_images.image = img
                label_images.pack(side="left", padx=10)

        # s'il y a besoin d'un champ de saisi on l'ajoute
        if self.afficher_saisi:
            self.entre = tk.Entry(frame_middle, width=30)
            self.entre.pack(side="top", pady=5)

            # On met le focus sur le champ de saisi
            self.entre.focus_set()

            # On bind la saisie pour que quand on clique le bouton entrer (return) on valide la saisie
            self.entre.bind("<Return>", lambda event: self.valide())

        # Le frame pour les boutons
        frame_bottom = self.graphique.creer_frame(cadre)
        frame_bottom.pack(side="top", pady=5)

        btn_ok = self.graphique.creer_button(frame_bottom, fonction=lambda: self.valide(), label="OK")
        btn_ok.pack(side="left")

        # Si y'a le champ de saisi on affiche le bouton annuler
        if self.afficher_saisi:
            btn_annuler = self.graphique.creer_button(frame_bottom, fonction=lambda: self.close(), label="Annuler")
            btn_annuler.pack(side="left", padx=10)

    def valide(self) -> None:
        """
        Valide la saisie entrée.

        ----------------------------------------------------------

        """
        # Si on veut utiliser une fonction spécifique pour le clique sur le bouton valider
        if self.command_valider:
            self.command_valider()

        # s'il y a la saisie, on récupère ce qui a été saisi et on le transforme en liste
        if self.afficher_saisi:
            list_carte = self.entre.get().split(" ")
            self.cartes_saisies = []
            for num_carte in list_carte:
                self.cartes_saisies.append(int(num_carte))
            list_num_valide = []
            for carte in self.cartes:
                list_num_valide.append(carte.num)

            # Class utilitaire qui contient la fonction pour verifier si list2 appartient à list1
            u = Utils()
            if u.verifie_list_contenant_element(list_num_valide, self.cartes_saisies):
                print("saisie valide ", self.cartes_saisies)
                self.graphique.fermer_fenetre(self.sous_fenetre)
            else:
                print("saisie invalide ", self.cartes_saisies)

        else:
            self.graphique.fermer_fenetre(self.sous_fenetre)

        self.is_button_valide_click = True

    def close(self):
        """
        Ferme la fenêtre.

        ----------------------------------------------------------

        """
        self.graphique.fermer_fenetre(self.sous_fenetre)

    def get_saisis(self):
        return self.cartes_saisies

    def get_is_button_valide_click(self) -> bool:
        """
        Retourne la valeur du bouton valide.

        ----------------------------------------------------------

        Return:
            True si il a validé sinon False
        """
        return self.is_button_valide_click

    def get_fenetre(self):
        return self.sous_fenetre
