from librairie.graphique.graphique_interface import GraphiqueInterface
from ecran.ecran import Ecran


class EcranProgress(Ecran):
    def __init__(self, graphique: GraphiqueInterface):
        """
        Initialise la classe EcranProgress.
        ----------------------------------------------------------

        Args:
            graphique (GraphiqueInterface) : l'instance de la classe Graphique

        """
        super().__init__()
        self.graphique = graphique
        self.fenetre_progress = None
        self.progress_bar = None
        self.label = None

    def initialiser_interface(self):
        self.fenetre_progress = self.graphique.creer_fenetre("Chargement", 800, 600)

        # Frame principal pour les éléments
        root_frame = self.graphique.creer_frame(self.fenetre_progress, bg="#93cb83")

        self.background_image = self.graphique.creer_image("images/ph.jpg", 800, 500)
        bg_image = self.graphique.creer_widget(root_frame, image=self.background_image)
        bg_image.pack(side="top")
        root_frame.place(relx=0.5, rely=1, anchor="s")

        # Création d'une barre de progression déterminée.
        self.progress_bar = self.graphique.creer_progress_bar(root_frame, orient="horizontal", length=500,
                                                              mode="determinate")
        self.progress_bar.pack(side="bottom", padx=500, pady=20)

        # Création d'une étiquette pour afficher le message
        self.label = self.graphique.creer_widget(root_frame, text="Préparez-vous!", bg="#93cb83",
                                                 font=("Verdana", 14))
        self.label.pack(pady=10)

        self.fenetre_progress.bind("<Key>", lambda event: self.on_key_pressed())

        # Vérifier la progression périodiquement en accélérant la barre de progression
        self.fenetre_progress.after(99, self.check_progress)

    def on_key_pressed(self):
        self.graphique.fermer_fenetre(self.fenetre_progress)

    def check_progress(self):
        if self.progress_bar['value'] >= 98:
            self.progress_bar.stop()
            self.label.config(text="APPUYER SUR UNE TOUCHE POUR CONTINUER", font=("Verdana", 10))
        else:
            self.progress_bar.step(1)
            self.fenetre_progress.after(60, self.check_progress)

    def afficher(self):
        self.graphique.ouvrir_fenetre(self.fenetre_progress)
