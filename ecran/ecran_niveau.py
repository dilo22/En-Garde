from librairie.graphique.graphique_interface import GraphiqueInterface
from enums.ecran_etat_enum import EcranEtat
from ecran.ecran import Ecran
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran


class EcranSelectionNiveau(Ecran):
    def __init__(self, graphic: GraphiqueInterface, view_manager_etat: GestionnaireEtatEcran):
        super().__init__()
        self.graphic = graphic
        self.view_selection_niveau = "Choix du niveau"
        self.view_manager_etat = view_manager_etat
        self.fenetre_selection_niveau = None

    def initialiser_interface(self):
        self.fenetre_selection_niveau = self.graphic.creer_fenetre(self.view_selection_niveau, 800, 600)

        # On crée le cadre qui va tout contenir.
        cadre = self.graphic.creer_frame(self.fenetre_selection_niveau, bg="#eaba61")
        cadre.pack(fill="both", expand=True)

        # Frame pour contenir le bouton image retour.
        frame = self.graphic.creer_frame(cadre, bg="#eaba61")
        frame.pack(side="top", padx=10, pady=10)

        # On crée l'image retour
        self.retour_image = self.graphic.creer_image("images/retour.png", 50, 50)

        # On crée le bouton retour qui va contenir l'image retour
        retour_button = self.graphic.creer_button(frame=frame, fonction=lambda: self.retour_action(), bg="#eaba61",
                                                  image=self.retour_image, width=50, height=50)
        retour_button.pack(side='left', pady=10, padx=10)

        vide = self.graphic.creer_frame(frame, bg="#eaba61", width=50, height=50)
        vide.pack(side="left", pady=10, padx=320)

        bouton_1 = self.graphic.creer_button(frame=cadre, fonction=lambda: self.jeu_action(EcranEtat.PLATEAU_JEU),
                                             bg="#df7d10", activebackground="#674424", label="Niveau Débutant",
                                             font=("Verdana", 14), width=15, height=17)
        bouton_1.pack(side="left", padx=40, pady=20, expand=True)

        bouton_2 = self.graphic.creer_button(frame=cadre,
                                             fonction=lambda: self.jeu_action(EcranEtat.PLATEAU_JEU_CLASSIQUE),
                                             bg="#df7d10", activebackground="#674424", label="Niveau Classique",
                                             font=("Verdana", 14), width=15, height=17)
        bouton_2.pack(side="left", padx=40, pady=20, expand=True)

        bouton_3 = self.graphic.creer_button(frame=cadre,
                                             fonction=lambda: self.jeu_action(EcranEtat.PLATEAU_JEU_AVANCER),
                                             bg="#df7d10", activebackground="#674424", label="Niveau Avancé",
                                             font=("Verdana", 14), width=15, height=17)
        bouton_3.pack(side="left", padx=40, pady=20, expand=True)

    def jeu_action(self, x: EcranEtat):
        """
        Ouvre l'écran de jeu qu'il faut selon le type choisi.

        ----------------------------------------------------------

        Args:
            x (EcranEtat): l'écran choisi

        """

        # Si l'écran de jeu, c'est debutant alors on met l'état à PLATEAU_JEU pour jouer avec les règles basique.
        if x == EcranEtat.PLATEAU_JEU:
            self.graphic.fermer_fenetre(self.fenetre_selection_niveau)
            self.view_manager_etat.set_etat(EcranEtat.PLATEAU_JEU)
            self.view_manager_etat.afficher_etat()

        # sinon si c'est classique alors on met l'état à PLATEAU_JEU_CLASSIQUE
        elif x == EcranEtat.PLATEAU_JEU_CLASSIQUE:
            self.graphic.fermer_fenetre(self.fenetre_selection_niveau)
            self.view_manager_etat.set_etat(EcranEtat.PLATEAU_JEU_CLASSIQUE)
            self.view_manager_etat.afficher_etat()
        # sinon si c'est avancer alors on met l'état à PLATEAU_JEU_AVANCER
        elif x == EcranEtat.PLATEAU_JEU_AVANCER:
            self.graphic.fermer_fenetre(self.fenetre_selection_niveau)
            self.view_manager_etat.set_etat(EcranEtat.PLATEAU_JEU_AVANCER)
            self.view_manager_etat.afficher_etat()

    def retour_action(self):
        self.graphic.fermer_fenetre(self.fenetre_selection_niveau)
        self.view_manager_etat.set_etat(EcranEtat.MENU)
        self.view_manager_etat.afficher_etat()

    def afficher(self):
        self.graphic.ouvrir_fenetre(self.fenetre_selection_niveau)
