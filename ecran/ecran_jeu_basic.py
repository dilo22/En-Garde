from element.pioche import Pioche
from element.joueur import Joueur
from enums.niveau_enum import NiveauEnum
from librairie.graphique.graphique_interface import GraphiqueInterface
from element.plateau import PlateauJeu
from enums.direction_enum import DirectionEnum
from utils.Utils import Utils
from ecran.ecran import Ecran

from ecran.dialog import Dialog
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran
from ecran.ecran_progress import EcranProgress


class EcranGameBasic(Ecran):
    def __init__(self, graphique: GraphiqueInterface, gestionnaire_etat_ecran: GestionnaireEtatEcran) -> None:
        """
        Initialise la classe ViewPlateau.
        ----------------------------------------------------------

        Args:
            graphique (GraphiqueInterface) : l'instance de la classe Graphique
            gestionnaire_etat_ecran (GestionnaireEtatEcran) : l'instance de la classe GestionnaireEtatEcran

        """
        super().__init__()
        self.graphique = graphique
        self.gestionnaire_etat_ecran = gestionnaire_etat_ecran
        self.fenetre_plateau_jeu = None
        self.label_niveau: NiveauEnum = NiveauEnum.BASE
        self.label_manche = None
        self.pioche = None
        self.canvas = None
        self.joueur1: Joueur = None
        self.joueur2: Joueur = None
        self.plateau: PlateauJeu = None
        self.joueur_actif: Joueur = None
        self.btn_avancer = None
        self.btn_reculer = None
        self.label_nbr_pioche = None
        self.btn_attaquer = None
        self.joueur_gagant = None
        self.manche = 1
        self.nbr_manche_gagant = 5
        self.fin_jeu = False
        self.adversaire_refuse_la_defense = False

    def initialiser_interface(self) -> None:
        """
        Initialise l'interface de la fenêtre.

        ----------------------------------------------------------

        Args:
            self (EcranGameBasic) : l'instance de la classe ViewPlateau

        """

        # initialisation de l'écran de progression
        ecran_progress = EcranProgress(self.graphique)
        ecran_progress.initialiser_interface()
        ecran_progress.afficher()

        # Création de la fenêtre
        self.fenetre_plateau_jeu = self.graphique.creer_fenetre("Jeu", 1400, 800)

        # Le frame principal
        cadre = self.graphique.creer_frame(self.fenetre_plateau_jeu, bg="#eaba61")
        cadre.pack(fill="both", expand=True)

        frame_top = self.graphique.creer_frame(cadre, bg="#eaba61")
        frame_top.pack(side="top", fill="both", expand=True)

        label_niveau = self.graphique.creer_widget(frame_top, text="Niveau : " + self.label_niveau.value, bg="white",
                                                   width=20, height=2, fg="black", relief="ridge")
        label_niveau.pack(side="left", expand=True)

        # manche
        self.label_manche = self.graphique.creer_widget(frame_top, text=f"Manche {self.manche}", font=("Verdana", 10),
                                                        width=20, height=2)
        self.label_manche.pack(side="left", expand=True)

        # On crée l'instance de pioche
        self.pioche = Pioche()
        self.pioche.affiche()

        cartes1 = self.pioche.get_initale_carte()
        cartes2 = self.pioche.get_initale_carte()

        # On crée les instances des deux joueurs
        self.joueur1 = Joueur(DirectionEnum.DROITE, "Allaoui", "Mounir", 0, cartes1)
        self.joueur2 = Joueur(DirectionEnum.GAUCHE, "Hiba", "Hedil", 22, cartes2)

        label_joueur1 = self.graphique.creer_widget(frame_top, text=f"{self.joueur1.prenom} {self.joueur1.nom}",
                                                    bg="white", width=20, height=2, fg="black")
        label_joueur1.pack(side="left", expand=True)

        label_joueur2 = self.graphique.creer_widget(frame_top, text=f"{self.joueur2.prenom} {self.joueur2.nom}",
                                                    bg="white", width=20, height=2, fg="black")
        label_joueur2.pack(side="left", expand=True)

        # Le frame pour les elements du milieu (la piste de jeu)
        frame_middle = self.graphique.creer_frame(cadre, bg="#eaba61")

        self.canvas = self.graphique.creer_canvas(frame_middle, bg="#eaba61")
        self.canvas.pack(fill="both", expand=True)

        # La piste pour les manches gagnées
        manche_joueur1 = PlateauJeu(graphique=self.graphique, fenetre=frame_middle, canvas=self.canvas, type="manche",
                                    largeur=30, hauteur=40, top_margin=30, left_margin=400, taille_piste=5)

        manche_joueur2 = PlateauJeu(graphique=self.graphique, fenetre=frame_middle, canvas=self.canvas, type="manche",
                                    largeur=30, hauteur=40, top_margin=30, left_margin=800, taille_piste=5)

        # On crée l'instance du plateau de jeu
        self.plateau = PlateauJeu(graphique=self.graphique, fenetre=frame_middle, canvas=self.canvas, type="piste",
                                  largeur=50, hauteur=60, top_margin=100, left_margin=175, taille_piste=23)

        # On va positionner les deux joueurs sur le plateau de jeu
        self.dessiner_player(self.joueur1, "blue")
        self.dessiner_player(self.joueur2, "red")

        # On donne la main au premier joueur
        self.joueur_actif = self.joueur1

        frame_middle.pack(side='top', fill="x", expand=True)

        # Le frame pour les éléments d'en bas
        frame_bottom = self.graphique.creer_frame(cadre, bg="#eaba61")
        frame_bottom.pack(side="bottom", fill="both", expand=True)

        # Création des trois sous-cadres à l'intérieur du cadre frame_bottom
        frame_gauche = self.graphique.creer_frame(frame_bottom, bg="#eaba61")

        # Placement des sous-cadres
        frame_gauche.pack(side="left", padx=10, pady=10)

        # Création des boutons Avancer et Reculer dans le cadre de gauche
        self.btn_avancer = self.graphique.creer_button(frame=frame_gauche, fonction=lambda: self.action_avancer(),
                                                       label="Avancer", width=13, height=2)
        self.btn_reculer = self.graphique.creer_button(frame=frame_gauche, fonction=lambda: self.action_reculer(),
                                                       label="Reculer", width=13, height=2)

        # Affichage des boutons avancer et reculer
        self.btn_avancer.pack(side="left", padx=5, pady=5)
        self.btn_reculer.pack(side="left", padx=5, pady=5)

        # Création du frame de la pioche
        frame_deck = self.graphique.creer_frame(frame_bottom)

        # Affiche le frame de la pioche
        frame_deck.pack(side="left")

        # On va créer l'image de la pioche
        self.img_pioche = self.graphique.creer_image("images/icone.ico", width=200, height=200)
        label_img_deck = self.graphique.creer_widget(frame_deck, image=self.img_pioche)

        # Affichage de la pioche
        label_img_deck.pack(fill="both", expand=True)

        self.label_nbr_pioche = self.graphique.creer_widget(frame_deck, text=f"nbr cartes restantes: "
                                                                             f"{self.pioche.nb_cartes_restantes}")
        self.label_nbr_pioche.pack(side="top")

        frame_droite = self.graphique.creer_frame(frame_bottom, bg="#eaba61")
        frame_droite.pack(side="left", padx=10, pady=10)

        # Bouton Attaquer dans le cadre de droite
        self.btn_attaquer = self.graphique.creer_button(frame=frame_droite, fonction=lambda: self.action_attaquer(),
                                                        label="Attaquer", width=13, height=2)

        # On actualise l'état des boutons
        self.actualiser_button()

        # Affichage des boutons
        self.btn_attaquer.pack(side="left", padx=5, pady=5)

    def dessiner_player(self, joueur: Joueur, couleur: str) -> None:
        """
        Positionne un joueur dans la piste de jeu.

        ----------------------------------------------------------

        Args:
            joueur (Joueur) : l'instance de la classe joueur (joueur) à positionner.
            couleur (couleur) : la couleur du joueur qu'il aura dans le plateau.

        """
        # Identifiant du joueur pour le tag
        # Chaque joueur à son tag unique
        # Comme ça on va le passe dans le canvas du rectangle et texte pour pouvoir supprimer le joueur
        player_tag = f"player_{joueur.direction}"

        # Largeur d'une case
        largeur_case = 50

        # Hauteur d'une case
        hauteur_case = 60

        # On ajoute un peu de margin pour que la piste ne soit pas collée en haut
        # Du coup sur y2 on doit faire top_margin + la valeur de la fin du rectangle (hauteur)
        top_margin = 100

        # Marge à gauche du canvas
        # On va faire l'addition dans x1 et x2 pour décaler à droite
        left_margin = 175

        # Coordonnées de la case
        x1 = left_margin + joueur.position_sur_le_plateau * largeur_case
        y1 = top_margin
        x2 = left_margin + (joueur.position_sur_le_plateau + 1) * largeur_case
        y2 = top_margin + hauteur_case

        # Création du joueur sur la case
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=couleur, outline="black", tags=("player", player_tag))
        self.canvas.create_text((x1 + x2) // 2, (y1 + y2) // 2, text=joueur.prenom, font=("Helvetica", 8),
                                tags=("player", player_tag))

    def dessiner_manche(self, manche_gagnee, largeur, hauteur, top_margin, left_margin, couleur):
        """
        Dessine une case manche dans la piste de manche.

        ----------------------------------------------------------

        Args:
            manche_gagnee (int) : les manches gagnées du joueur.
            largeur (int) : largeur de la case
            hauteur (int) : hauteur de la case
            top_margin (int) : margin top de la case
            left_margin (int) : margin left de la case
            couleur (string) : la couleur de la case en hexa

        """
        # Identifiant du joueur pour le tag
        # Chaque joueur à son tag unique
        # Comme ça on va le passe dans le canvas du rectangle et texte pour pouvoir supprimer le joueur
        manche_tag = f"{manche_gagnee}"

        # Largeur d'une case
        largeur_case = largeur

        # Hauteur d'une case
        hauteur_case = hauteur

        # On ajoute un peu de margin pour que la piste ne soit pas collée en haut
        # Du coup sur y2 on doit faire top_margin + la valeur de la fin du rectangle (hauteur)
        top_margin = top_margin

        # Marge à gauche du canvas
        # On va faire l'addition dans x1 et x2 pour décaler à droite
        left_margin = left_margin

        # Coordonnées de la case
        x1 = left_margin + (manche_gagnee - 1) * largeur_case
        y1 = top_margin
        x2 = left_margin + manche_gagnee * largeur_case
        y2 = top_margin + hauteur_case

        # Création du joueur sur la case
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=couleur, outline="black", tag=manche_tag)
        self.canvas.create_text((x1 + x2) // 2, (y1 + y2) // 2, text=manche_gagnee, font=("Helvetica", 8),
                                tag=manche_tag)

    def get_autre_player(self) -> Joueur:
        """
        Cherche l'autre joueur.

        ----------------------------------------------------------

        Return :
            Joueur : Retourne le joueur

        """
        if self.joueur_actif == self.joueur1:
            return self.joueur2
        else:
            return self.joueur1

    def actualiser_piste(self) -> None:
        """
        Actualise la piste de jeu.

        ----------------------------------------------------------

        """
        # On efface les joueurs actuels sur le canvas
        self.canvas.delete("player")

        # On dessine à nouveau les joueurs sur le canvas
        self.dessiner_player(self.joueur1, "blue")
        self.dessiner_player(self.joueur2, "red")

        fin_manche = self.verifier_fin_manche()
        # On vérifie si c'est la fin de la manche
        if fin_manche:
            message = f"Fin de la manche {self.manche} \n le joueur gagnant est: {self.joueur_gagant.prenom}"

            # On va ouvrir le dialog de fin de jeu
            Dialog(self.graphique, fenetre=self.fenetre_plateau_jeu, titre="Fin manche", msg=message,
                   afficher_saisi=False)
            print(f"voici la manche{self.manche}")

            self.manche += 1
            if self.joueur_actif == self.joueur1:
                self.dessiner_manche(self.joueur1.manche_gagnee, 30, 40, 30, 400, "blue")
            elif self.joueur_actif == self.joueur2:
                self.dessiner_manche(self.joueur2.manche_gagnee, 30, 40, 30, 800, "red")

            print(f"voici la manche{self.manche}")

            # On réinitialise la piste de jeu, pioche et les cartes des joueurs
            self.reset_manche()

        fin_jeu = self.verifier_fin_jeu()
        # Ensuite on vérifie si c'est la fin de jeu
        if fin_jeu:
            print("Le jeu est fini")
            message = f"Fin du jeu à la {self.manche}e manche \n le joueur gagnant est: {self.joueur_gagant.prenom}"
            Dialog(self.graphique, fenetre=self.fenetre_plateau_jeu, titre="Fin de jeu", msg=message,
                   afficher_saisi=False)

    def actualiser_button(self):
        """
        Actualise les boutons.

        ----------------------------------------------------------

        """
        # On désactive le bouton "Reculer" si le joueur est à la position 0, 1, 22 ou 23
        if self.joueur_actif.position_sur_le_plateau in [0, 1, 21, 22]:
            self.btn_reculer.config(state="disabled")
        else:
            self.btn_reculer.config(state="normal")

        if self.plateau.is_attaque_possible(self.joueur_actif, self.get_autre_player().position_sur_le_plateau):
            self.btn_attaquer.config(state="normal")
        else:
            self.btn_attaquer.config(state="disabled")

    def actualiser_pioche(self) -> None:
        """
        Actualise la Pioche (pioche) pour afficher le nombre de cartes restantes de la pioche.

        ----------------------------------------------------------

        """

        self.label_nbr_pioche.config(text=f"nbr cartes restantes: {self.pioche.nb_cartes_restantes}")
        self.pioche.affiche()

    def actualiser_manche(self):
        """
        Actualise la manche.

        ----------------------------------------------------------

        """
        self.label_manche.config(text=f"Manche {self.manche}")

    def action_avancer(self) -> None:
        """
        Avance le joueur actif selon la/les carte(s) choisis et peut tout de même attaquer avec le bouton attaquer.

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

        if cartes_saisies:
            # Class utilitaire qui contient la fonction pour verifier si list2 appartient à list1
            u = Utils()

            # On vérifie si le numéro saisi est bien dans la liste des cartes du joueur.
            if u.verifie_list_contenant_element([card.num for card in self.joueur_actif.cartes], cartes_saisies):
                # Si on a saisi plusieurs cartes, on recommence, car il faut saisir qu'une carte valide
                if (len(cartes_saisies)) > 1:
                    print("saisi multiple veuillez choisir une carte")
                    self.action_avancer()
                    return

                adversaire_position = self.get_autre_player().position_sur_le_plateau

                # on va déplacer le joueur sur le plateau
                if self.plateau.avancer(self.joueur_actif, cartes_saisies[0], adversaire_position):
                    self.joueur_actif.pioche_carte(self.pioche)
                    self.actualiser_pioche()
                    self.actualiser_piste()
                    self.passer_joueur_suivant()
                    self.actualiser_button()

    def action_attaquer(self) -> None:
        """
        Attaque l'autre joueur selon la/les carte(s) choisis.

        ----------------------------------------------------------

        """
        message = f"Choisissez une/des carte(s) parmi celles-ci :"
        title = "Choix de la carte"
        carte_attaque_possible = self.plateau.get_card_possible(self.joueur_actif,
                                                                self.get_autre_player().position_sur_le_plateau)

        # On ouvre une dialog qui permet la saisie pour demander la carte qu'on va jouer
        # On demande à l'utilisateur de choisir une carte.
        dialog = Dialog(self.graphique, self.fenetre_plateau_jeu, title, message, carte_attaque_possible, True)

        # On attend que la fenêtre se ferme
        self.fenetre_plateau_jeu.wait_window(dialog.get_fenetre())

        # On récupère la saisie
        num_cartes = dialog.get_saisis()

        if num_cartes:
            # on va déplacer le joueur sur le plateau
            if self.plateau.attaquer(self.joueur_actif, num_cartes[0], self.get_autre_player().position_sur_le_plateau):
                self.joueur_actif.pioche_carte(self.pioche)
                self.actualiser_pioche()
                self.actualiser_piste()
                self.passer_joueur_suivant()
                self.actualiser_button()

    def action_reculer(self):
        message = f"Choisissez une/des carte(s) parmi celles-ci :"
        title = "Choix de la carte"

        # On ouvre une dialog qui permet la saisie pour demander la carte qu'on va jouer
        # On demande à l'utilisateur de choisir une carte.
        dialog = Dialog(self.graphique, self.fenetre_plateau_jeu, title, message, self.joueur_actif.cartes, True)

        # On attend que la fenêtre se ferme
        self.fenetre_plateau_jeu.wait_window(dialog.get_fenetre())

        num_cartes = dialog.get_saisis()

        if num_cartes:
            if len(num_cartes) > 1:
                print("saisi incorecte")
            else:
                adversaire_position = self.get_autre_player().position_sur_le_plateau
                # on va déplacer le joueur sur le plateau
                if self.plateau.reculer(self.joueur_actif, num_cartes[0]):
                    self.joueur_actif.pioche_carte(self.pioche)
                    self.actualiser_pioche()
                    self.actualiser_piste()
                    self.passer_joueur_suivant()
                    self.actualiser_button()

    def passer_joueur_suivant(self) -> None:
        """
        Donne le tour au joueur suivant.

        ----------------------------------------------------------

        """
        # On va passer le tour à l'autre joueur
        if self.joueur_actif == self.joueur1:
            self.joueur_actif = self.joueur2
        else:
            self.joueur_actif = self.joueur1

    def afficher(self) -> None:
        """
        Affiche la fenêtre où l'on va jouer.

        ----------------------------------------------------------

        """
        self.graphique.ouvrir_fenetre(self.fenetre_plateau_jeu)

    def verifier_fin_manche(self) -> bool:
        """
        Vérifie si y'a fin de manche.

        ----------------------------------------------------------

        Return:
            True si la manche est finie, False sinon.
        """
        # S'il ne reste pas de carte à piocher, le joueur qui a le plus avancer à gagner la manche
        if self.pioche.nb_cartes_restantes == 0:
            print("Verification de joueur gagnant")
            nombre_avancer_joueur1 = 0
            nombre_avancer_joueur2 = 0
            # On récupère le nombre d'avancer du joueur 1
            if self.joueur1.direction == DirectionEnum.DROITE:
                nombre_avancer_joueur1 = self.joueur1.position_sur_le_plateau
            else:
                nombre_avancer_joueur1 = 23 - self.joueur1.position_sur_le_plateau
            print("nombre d'avancement du joueur 1", nombre_avancer_joueur1)

            # On récupère le nombre d'avancer du joueur 2
            if self.joueur2.direction == DirectionEnum.DROITE:
                nombre_avancer_joueur2 = self.joueur2.position_sur_le_plateau
            else:
                nombre_avancer_joueur2 = 23 - self.joueur2.position_sur_le_plateau
            print("nombre d'avancement du joueur 2", nombre_avancer_joueur2)

            # Si le joueur 1 a plus avancé que le joueur 2 il gagne sinon le joueur 2 ou égalité
            if nombre_avancer_joueur1 > nombre_avancer_joueur2:
                self.joueur_gagant = self.joueur1
                self.joueur_gagant.manche_gagnee += 1
                return True
            if nombre_avancer_joueur2 > nombre_avancer_joueur1:
                self.joueur_gagant = self.joueur2
                self.joueur_gagant.manche_gagnee += 1
                return True
            if nombre_avancer_joueur1 == nombre_avancer_joueur2:
                self.joueur_gagant = None
                return True

        # Si les deux joueurs sont sur la même position (case) le joueur gagnant est le joueur actif,
        # car il y a eu une attaque par le joueur_actif.
        if self.joueur1.position_sur_le_plateau == self.joueur2.position_sur_le_plateau:
            self.joueur_gagant = self.joueur_actif
            self.joueur_gagant.manche_gagnee += 1
            return True
        # Si l'adversaire refuse de se défendre en cas d'une parade alors le joueur actif gagne
        if self.adversaire_refuse_la_defense:
            self.joueur_gagant = self.joueur_actif
            self.joueur_gagant.manche_gagnee += 1
            return True
        # Si le joueur adverse n'a plus de carte pour se déplacer alors le joueur_actif gagne
        if self.joueur_adverse_peut_pas_bouger():
            self.joueur_gagant = self.joueur_actif
            self.joueur_gagant.manche_gagnee += 1
            return True

        return False

    def verifier_fin_jeu(self) -> bool:
        """
        Vérifie si y'a fin de jeu.

        ----------------------------------------------------------

        Return:
            True si le jeu est fini, False sinon.
        """
        if self.joueur_actif.manche_gagnee == self.nbr_manche_gagant:
            self.joueur_gagant = self.joueur_actif
            return True

        return False

    def joueur_adverse_peut_pas_bouger(self) -> bool:
        """
        Vérifie si le joueur ne peut plus bouger.

        ----------------------------------------------------------

        Return:
            True si le jeu est fini, False sinon.
        """

        postion_adversaire = self.joueur_actif.position_sur_le_plateau

        # Si le joueur ne peut pas ni avancer ni reculer alors il a perdu
        if self.get_autre_player().peut_avancer(postion_adversaire) or self.get_autre_player().peut_reculer():
            return False
        return True

    def reset_manche(self):
        """
        Reinitialise tout le plateau de jeu (la piste, la pioche, les boutons et les cartes des joueurs).

        ----------------------------------------------------------

        """
        cartes1 = self.pioche.get_initale_carte()
        cartes2 = self.pioche.get_initale_carte()

        # On crée les instances des deux joueurs
        self.joueur1.position_sur_le_plateau = 0
        self.joueur1.init_cartes(cartes1)
        self.joueur2.position_sur_le_plateau = 22
        self.joueur2.init_cartes(cartes2)

        # On crée l'instance de pioche
        self.pioche = Pioche()
        self.pioche.affiche()

        self.joueur_actif = self.joueur1
        self.adversaire_refuse_la_defense = False
        self.actualiser_manche()
        self.actualiser_piste()
        self.actualiser_pioche()
