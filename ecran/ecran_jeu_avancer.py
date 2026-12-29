from ecran.ecran_jeu_classique import ViewGameClassique
from enums.niveau_enum import NiveauEnum


class EcranGameAvancer(ViewGameClassique):
    label_niveau = NiveauEnum.AVANCER

    def actions(self, values):
        options = super().actions(values)
        target = self.autre().position_sur_le_plateau
        if len(values)>1 and self.plateau.peut_avancer_et_attaquer(
                self.joueur_actif.position_sur_le_plateau, sum(values), target):
            options["attaquer"] = target
        return options
