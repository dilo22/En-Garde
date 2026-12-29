from tkinter import messagebox
from ecran.ecran_jeu_basic import EcranGameBasic
from enums.niveau_enum import NiveauEnum


class ViewGameClassique(EcranGameBasic):
    label_niveau = NiveauEnum.CLASSIQUE
    multiple = True

    def parade(self, values):
        q = self.autre()
        if not self.plateau.is_defend_possible(q, values):
            return False
        self.vue.hidden = True
        self.vue.draw()
        self.vue.update_idletasks()
        if messagebox.askyesno("Parade", f"{q.prenom}, parer avec {len(values)} × {values[0]} ?",
                               parent=self.fenetre_plateau_jeu):
            return self.plateau.defend(q, values)
        return False
