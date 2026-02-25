from enum import Enum


class EcranEtat(Enum):
    MENU = 1
    SELECTION_NIVEAU = 2
    LOGIN = 3
    PROGRESS = 4
    PLATEAU_JEU = 5
    PLATEAU_JEU_CLASSIQUE = 6
    PLATEAU_JEU_AVANCER = 7
    REFLE_JEU = 8
