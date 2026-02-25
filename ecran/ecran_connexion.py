import tkinter as tk
from librairie.graphique.graphique_interface import GraphiqueInterface
from enums.ecran_etat_enum import EcranEtat
from ecran.ecran import Ecran
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran


class EcranLogin(Ecran):
    def __init__(self, graphic: GraphiqueInterface, gestionnaire_etat_ecran: GestionnaireEtatEcran):
        super().__init__()
        self.graphic = graphic
        self.gestionnaire_etat_ecran = gestionnaire_etat_ecran
        self.fenetre_login = None
        self.prenom_player1 = None
        self.prenom_player2 = None
        self.frame_bottom = None
        self.btn_valider = None
        self.btn_annuler = None

    def initialiser_interface(self):
        self.fenetre_login = self.graphic.creer_fenetre("Login", 500, 300, "images/icone.ico")

        # Le frame principal
        cadre = self.graphic.creer_frame(fenetre=self.fenetre_login)
        cadre.pack(fill="both", expand=True)

        # Le frame pour les éléments d'en haut
        frame_top = self.graphic.creer_frame(cadre)

        # Le fame pour les informations à gauche
        frame_top_player1 = self.graphic.creer_frame(frame_top)

        title_label1 = self.graphic.creer_widget(frame=frame_top_player1, text="player 1")
        title_label1.pack(side="bottom")

        frame_top_player1.pack(side="left", expand=True)

        # Le fame pour les informations à droite
        frame_top_player2 = self.graphic.creer_frame(frame_top)

        title_label2 = self.graphic.creer_widget(frame_top_player2, text="player 2")
        title_label2.pack(side="bottom")

        frame_top_player2.pack(side="top", expand=True)

        frame_top.pack(side="top", fill="both", expand=True)

        # Label "Prenom"
        label_prenom_player1 = self.graphic.creer_widget(frame_top_player1, text="Prenom", padx=10)
        label_prenom_player1.pack(side="left")

        # Ajout d'une zone de texte
        self.prenom_player1 = tk.Entry(frame_top_player1)
        self.prenom_player1.pack(side="left")

        # Label "Prenom"
        label_prenom_player2 = self.graphic.creer_widget(frame_top_player2, text="Prenom", padx=10)
        label_prenom_player2.pack(side="left")

        # Ajout d'une zone de texte
        self.prenom_player2 = tk.Entry(frame_top_player2)
        self.prenom_player2.pack(side="right")

        # Le frame pour les éléments du milieu
        frame_middle = self.graphic.creer_frame(cadre, bg="#eaba61")
        frame_middle.pack(side="top", fill="x", expand=True)

        # Le frame pour les éléments d'en bas
        self.frame_bottom = self.graphic.creer_frame(cadre, bg="#eaba61")
        self.frame_bottom.pack(side="bottom", fill="x", expand=True)

        # Création des boutons avancer et reculer
        self.btn_valider = tk.Button(self.frame_bottom, text="Valider", command=lambda: self.valider())
        self.btn_annuler = tk.Button(self.frame_bottom, text="Annuler", command=exit)

        # Affichage des boutons avancer et reculer
        self.btn_valider.pack(side="right", padx=10, expand=True)
        self.btn_annuler.pack(side="right", padx=10, expand=True)

    def valider(self):
        print(f"On a validé avec le player1: {str(self.prenom_player1.get())} et le player2: "
              f"{str(self.prenom_player2.get())}")
        self.graphic.creer_fenetre(self.fenetre_login)
        self.gestionnaire_etat_ecran.set_etat(EcranEtat.PROGRESS)
        self.gestionnaire_etat_ecran.afficher_etat()

    def get_saisie1(self):
        return str(self.prenom_player1)

    def get_saisie2(self):
        return str(self.prenom_player2)

    def afficher(self):
        self.graphic.ouvrir_fenetre(self.fenetre_login)
