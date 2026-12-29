from element.pioche import Pioche
from element.joueur import Joueur
from enums.niveau_enum import NiveauEnum
from element.plateau import PlateauJeu
from enums.direction_enum import DirectionEnum
from ecran.ecran import Ecran
from tkinter import messagebox
from ecran.duel import Duel


class EcranGameBasic(Ecran):
    label_niveau = NiveauEnum.BASE
    multiple = False

    def __init__(self, graphique, gestionnaire_etat_ecran):
        self.graphique = graphique
        self.gestionnaire_etat_ecran = gestionnaire_etat_ecran

    def initialiser_interface(self):
        w = self.fenetre_plateau_jeu = self.graphique.creer_fenetre("En Garde", 1440, 810)
        width = min(1440, w.winfo_screenwidth()-40, (w.winfo_screenheight()-90)*16//9)
        w.geometry(f"{width}x{width*9//16}")
        w.minsize(720, 405)
        self.plateau = PlateauJeu(self.graphique, w, None, "piste", 0, 0, 0, 0, 23)
        self.joueur1 = Joueur(DirectionEnum.DROITE, "Allaoui", "Mounir", 0, [])
        self.joueur2 = Joueur(DirectionEnum.GAUCHE, "Hiba", "Hedil", 22, [])
        self.manche = 1
        self.distribuer()
        self.vue = Duel(w, self)

    def afficher(self):
        self.graphique.ouvrir_fenetre(self.fenetre_plateau_jeu)

    def distribuer(self):
        self.pioche = Pioche()
        for p, pos in ((self.joueur1, 0), (self.joueur2, 22)):
            p.deplacer_joueur(pos)
            p.cartes = p.init_cartes(self.pioche.get_initale_carte())
        self.joueur_actif = self.joueur1

    def autre(self):
        return self.joueur2 if self.joueur_actif is self.joueur1 else self.joueur1

    def actions(self, values):
        if not values:
            return {}
        a, b = self.joueur_actif.position_sur_le_plateau, self.autre().position_sur_le_plateau
        sign = 1 if a < b else -1
        n = values[0]
        options = {}
        if len(values) == 1:
            if n < abs(b-a):
                options["avancer"] = a + sign*n
            if 0 < a-sign*n < 22:
                options["reculer"] = a-sign*n
        if n == abs(b-a) and (len(values)==1 or self.multiple and len(set(values))==1):
            options["attaquer"] = b
        return options

    def parade(self, values):
        return False

    def jouer(self, key, values):
        if key not in self.actions(values):
            return
        before = [p.position_sur_le_plateau for p in (self.joueur1, self.joueur2)]
        p, b = self.joueur_actif, self.autre().position_sur_le_plateau
        if key == "reculer":
            self.plateau.reculer(p, values[0])
        elif key == "avancer":
            self.plateau.avancer(p, values[0], b)
        else:
            # En attaque indirecte, la dernière carte est la frappe.
            if values[0] != abs(p.position_sur_le_plateau-b):
                for n in values[:-1]:
                    self.plateau.avancer(p, n, b)
                values = values[-1:]
            if self.parade(values):
                p.defausser_carte(values)
            else:
                self.plateau.attaquer(p, values[0], b)
                if len(values)>1:
                    p.defausser_carte(values[1:])
        p.pioche_carte(self.pioche)
        self.vue.transition(before, self.fin_tour)

    def fin_tour(self):
        p, q = self.joueur_actif, self.autre()
        a, b = self.joueur1.position_sur_le_plateau, self.joueur2.position_sur_le_plateau
        if a == b:
            winner, reason = p, "Touché !"
        elif not self.pioche.nb_cartes_restantes:
            winner = None if a == 22-b else self.joueur1 if a > 22-b else self.joueur2
            reason = "Pioche épuisée."
        else:
            self.joueur_actif = q
            if any(self.actions([c.num]) for c in q.cartes):
                return
            winner, reason = p, "Aucun déplacement possible."
        w = self.fenetre_plateau_jeu
        result = "Manche nulle."
        if winner:
            winner.manche_gagnee += 1
            result = f"{winner.prenom} gagne la manche."
            if winner.manche_gagnee == 5:
                if not messagebox.askyesno("Victoire", f"{winner.prenom} remporte le duel !\nRejouer ?", parent=w):
                    w.after_idle(w.destroy)
                    return
                p.manche_gagnee = q.manche_gagnee = 0
                self.manche = 1
                self.distribuer()
                return
        messagebox.showinfo(f"Manche {self.manche}", reason+"\n"+result, parent=w)
        self.manche += 1
        self.distribuer()
