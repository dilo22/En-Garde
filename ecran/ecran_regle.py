import tkinter as tk
from ecran.gestionnaire_etat_ecran import GestionnaireEtatEcran
from librairie.graphique.graphique_interface import GraphiqueInterface
from ecran.ecran import Ecran


class ReglesJeu(Ecran):
    def __init__(self, graphique: GraphiqueInterface, gestionnaire_etat_ecran: GestionnaireEtatEcran) -> None:
        self.graphique = graphique
        self.gestionnaire_etat_ecran = gestionnaire_etat_ecran
        self.fenetre = None

    def ouvrir(self, parent):
        if self.fenetre is not None and self.fenetre.winfo_exists():
            self.fenetre.deiconify()
            self.fenetre.lift()
            return
        self.fenetre = tk.Toplevel(parent)
        self.fenetre.transient(parent)
        self.fenetre.title("Règles du jeu")
        self.fenetre.geometry("1000x500")
        self.initialiser_interface()

    def initialiser_interface(self):
        self.ajouter_titre("Règles du jeu", "Helvetica", 18, "bold")
        self.canvas = tk.Canvas(self.fenetre)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(self.fenetre, command=self.canvas.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Configurer la barre de défilement
        self.canvas.configure(yscrollcommand=scrollbar.set)
        self.fenetre.bind("<MouseWheel>", lambda event: self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units"))

        # Conteneur principal pour les règles
        self.regles_container = tk.Frame(self.canvas)
        self.regles_container.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        section = self.canvas.create_window((0, 0), window=self.regles_container, anchor=tk.NW)

        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(section, width=e.width))

        # Niveau 1 : Règles de base
        titre_niveau1 = "Niveau 1 : Règles de base (débutant)"

        texte_niveau1 = """
        Matériel :
        - 2 Marqueurs
        - 25 cartes Escrime (cinq pour chaque valeur de 1 à 5)
        - 1 plateau de jeu (piste)
        - 2 escrimeurs (figurines)

        Déroulement du jeu :
        - Les joueurs se placent sur la piste, chaque joueur choisissant un escrimeur.
        - Chaque manche débute avec les escrimeurs aux extrémités de la piste et 5 cartes en main pour chaque joueur.
        - Les joueurs jouent alternativement une carte pour déplacer leur escrimeur.
        - Attaquer en arrivant exactement sur la case adverse permet de gagner la manche.
        - Une manche se termine si un joueur porte un coup à son adversaire ou si un joueur ne peut plus bouger. Sinon, elle se termine quand la dernière carte est piochée.
        - Le joueur qui gagne une manche avance son marqueur d'une case. Gagne celui dont le marqueur atteint la case 5.
        """

        self.ajouter_niveau(titre_niveau1, texte_niveau1)

        # Niveau 2 : Règles classiques
        titre_niveau2 = "Niveau 2 : Règles classiques"

        texte_niveau2 = """
            Ajouts :
            - Les attaques peuvent être parées.
            - Un joueur peut renforcer son attaque en jouant plusieurs cartes de même valeur.
            - L'adversaire peut parer l'attaque en jouant le même nombre de cartes de même valeur.
        
            Fin de manche :
            - Si toutes les cartes sont piochées sans qu'un joueur ne gagne, le joueur avec le plus de cartes pour une attaque immédiate gagne.
            - Sinon, la manche est gagnée par le joueur dont l'escrimeur a le plus avancé sur la piste en cas d'égalité de cartes.
            """

        self.ajouter_niveau(titre_niveau2, texte_niveau2)

        # Niveau 3 : Règles avancées
        titre_niveau3 = "Niveau 3 : Règles avancées"

        texte_niveau3 = """
            Nouvelle possibilité :
            - Les joueurs peuvent avancer et attaquer en même temps en utilisant plusieurs cartes dans un même tour.
            - L'adversaire peut parer ou battre en retraite (reculer sur la piste) après une attaque et mouvement simultanés.
        
            Fin de manche :
            - Si un joueur a avancé et attaqué, son adversaire doit parer ou battre en retraite s'il ne peut faire ni l'un ni l'autre, il perd immédiatement.
            - Si le défenseur bat en retraite, la manche est gagnée par le joueur dont l'escrimeur a le plus avancé, sans comparaison des cartes en main.
            """

        self.ajouter_niveau(titre_niveau3, texte_niveau3)

    def ajouter_titre(self, texte: str, police: str, taille: int, style: str):
        titre = tk.Label(self.fenetre, text=texte, font=(police, taille, style))
        titre.pack(pady=10)

    def ajouter_niveau(self, titre: str, texte: str):
        niveau = tk.LabelFrame(self.regles_container, text=titre, padx=10, pady=10)
        niveau.pack(padx=10, pady=10, fill="both", expand=True)

        label_niveau = tk.Label(niveau, text=texte, justify="left")
        label_niveau.pack(anchor="w", padx=10, pady=5)
        niveau.bind("<Configure>", lambda e: label_niveau.configure(wraplength=max(100, e.width-54)))
        return niveau
