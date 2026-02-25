######################
# Projet Description #
######################

## Description générale :
Ce projet comporte plusieurs classes et modules conçus pour créer une interface de jeu flexible et modulaire. 
Voici un aperçu des principales composantes :

### Classe Ecran
La classe `Ecran` contient les prototypes des fonctions utilisées dans tous les écrans du jeu.

### Classe EcranGameAvancer
Cette classe étend la classe `EcranGameClassique`, qui inclut déjà les règles du jeu de base. Nous surchargeons la méthode `action_avancer()` pour ajouter une nouvelle règle spécifique à l'action d'avancer suivie d'une attaque.

### Classe Dialog
La classe `Dialog` est utilisée pour afficher une boîte de dialogue. Elle est personnalisée pour tirer parti de la bibliothèque graphique du projet, offrant plus d'options que celles disponibles dans tkinter.

### Module graphique
Nous avons créé un module graphique permettant de changer d'interface sans perturber le reste du programme. Cela évite d'inclure tkinter dans tous les fichiers.

### Gestionnaire d'état
Un gestionnaire d'état a été mis en place pour gérer les pages, c'est-à-dire les écrans d'affichage. Nous utilisons des énumérations pour identifier nos écrans plutôt que des identifiants ou des chaînes de caractères.

## Améliorations potentielles
Pour améliorer ce projet, nous avons envisagé les ajouts suivants :

-Page de connexion : Intégrer une page de connexion où les joueurs peuvent saisir leurs prénoms. Ces prénoms seraient récupérés pour être affichés sur le plateau de jeu.
-Page de paramètres : Créer une page permettant de modifier les couleurs des écrans, d'ajouter une musique de fond et de changer la langue du jeu.

## Comment lancer le jeu
Pour lancer le jeu, exécutez le fichier `main.py` avec la commande suivante :
"""python3 main.py"""

Ce projet est en constante évolution, et ces informations peuvent être mises à jour à mesure que de nouvelles fonctionnalités sont implémentées.