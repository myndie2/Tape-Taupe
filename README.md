![alt text](pictureReadme/bordereaupolytech.png)

# Projet Image et Interaction IG3: Tape Taupe

## Introduction.
Nous avons créé un jeu vidéo de type "Tape Taupe", en langage python, dans le cadre de la formation IG3 à Polytech Montpellier. Ce README fournit un guide pour comprendre les règles du jeu, suivre le développement, et exécuter le programme.<br>

## Règles et Utilisations du jeu
### Jeu en mode solo
Pour jouer au jeu nous vous proposons de vous placer sur la branche main, si vous souhaité avoir accès à la base de données qui stocke les statistiques, il faut se placer sur feature_main_database (le jeu sera extrêmement lent par manque de puissance de nos appareils).<br>
Le joueur sera face à un ordinateur et devant lui, une grille composée de 3 ArUco sera posée sur une table. Cette grille sera filmée par une webcam, capable de détecter lorsqu’un ArUco est caché.<br>

Sur l’écran de l’ordinateur, une grille de 3 cases s’affichera. Une taupe apparaîtra aléatoirement dans l'une des cases. Cette case correspondra à l’une des positions des ArUco sur la grille physique face au joueur. Le joueur devra cacher l'ArUco concerné à l’aide d’un marteau ou de sa main pour éliminer la taupe. Sur l'écran d'ordinateur, un marteau apparaît sur la case frappée. A chaque coup, son score augmentera de 10 points. Une fois tapée, la taupe restera affichée brièvement dans un état de "mort".<br>

Toutefois, le joueur devra faire attention à ne pas cacher le mauvais ArUco. S’il se trompe, il perdra une de ses 3 vies. <br>

### Jeu multiplayer
En mode multiplayer, deux joueurs s’affrontent : le plus rapide à cacher le bon ArUco remporte les points. Les joueurs rentrent le niveau qu'ils souhaitent, le plus grand niveau choisi sera le niveau du jeu.<br>

### Difficulté et bonus 
Nous avons rajouté à notre projet: <br>
- Statistique des joueurs <br>
- Base de données pour les statistiques du joueur <br>
- Plusieurs niveau de difficulté (temps qui s'accélère) <br>
- Nous avons mis un son en fond du jeu <br>
- Nous avons ajouté un bruit à chaque fois que la taupe est tapée <br>

## Installation du jeu en mode solo

![alt text](pictureReadme/interfacesolo.png)

Pour **installer le jeu**, assurez-vous que les trois marqueurs ArUco sont alignés et bien visibles par la caméra, et que celle-ci est stable. Vous pouvez ouvrir votre caméra pour vérifier que tout est correctement positionné. <br>

Pour **lancer le jeu**, entrez la commande suivante dans votre terminal : `python3 main.py` (ou `python` selon la version installée sur votre machine). Indiquez ensuite les numéros des marqueurs ArUco en partant de la droite vers la gauche. Le jeu commencera automatiquement. <br>

À la **fin de la partie**, lorsque les statistiques s'affichent, appuyez sur la touche `q` de votre clavier jusqu’à ce que toutes les fenêtres se ferment. <br>

## Installation du jeu en mode multiplayer

![alt text](pictureReadme/interfacemulti.png)

Pour **installer le jeu**, assurez-vous que les six marqueurs ArUco sont alignés et bien visibles par la caméra, et que celle-ci est stable. Vous pouvez ouvrir votre caméra pour vérifier que tout est correctement positionné. <br>

Pour **lancer le jeu**, entrez la commande suivante dans votre terminal : `python3 mainMultiplayer.py` (ou `python` selon la version installée sur votre machine). Indiquez ensuite les numéros des marqueurs ArUco en partant de la droite vers la gauche. le joueur tout à droite sera le premier joueur. Le jeu commencera automatiquement. <br>

À la **fin de la partie**, lorsque les statistiques s'affichent, appuyez sur la touche `q` de votre clavier jusqu’à ce que toutes les fenêtres se ferment. <br>

## Architecture du code

### Types utilisés

- Classe `Timer` : La classe Timer permet de gérer le chronomètre du jeu et de calculer la vitesse moyenne du joueur qui servira aux statistiques de celui-ci.<br>
- Classe `GridPlayer` : La classe GridPlayer permet de gerer la grille de aruco sur la table du joueur. Elle verifie qu'un seul et UNIQUE aruco est caché sinon on enleve une vie.<br>
- Classe `Player` : La classe Player permet de gérer les actions d'un joueur: ajouter des points, réduire le nombre de vies, gérer l'action du joueur lorsqu'il cache un ArUco, incrémenter le nombre de taupes, calculer les statistiques du joueur à la fin du jeu.<br>
- Classe `MultiJoueur` : La classe multiJoueur permet de gérer plusieurs joueurs en meme temps dans la version bonus.<br>
- Classe `MoleGrid` : La classe MoleGrid permet de gérer les actions sur la grille de Taupe qui apparait donc sur l'écran de l'ordinateur.<br>
- Classe `Interface` : La classe permet de gérer l'interface graphique du jeu en mode solo.<br>
- Classe `InterfaceMultiplayer` : La classe permet de gérer l'interface graphique du jeu en mode multiplayer.<br>
- Classe `Camera` : La classe permet de gérer l'aspect technique de la caméra et de détecter les marqueurs ArUco.<br>

### Liste des Fonctionnalité Et Specifications
![alt text](pictureReadme/ListeSpécificationEtFonctionnalités.png)

### Diagramme UML
![alt text](pictureReadme/uml.jpg)

### Planning et Répartition du travail
Pour nous organiser nous avons mis en place un Gantt:
![alt text](pictureReadme/Gantt1.jpg)
![alt text](pictureReadme/Gantt3.jpg)

### Bibliotheque utilisé

- cv2 représente openCV <br>
- np représente numpy <br>
- time <br>
- threading <br>

(cf: environnementfinal(1))

## Auteures
![alt text](pictureReadme/camille.png) FARAMOND Camille <br>
![alt text](pictureReadme/myndie.png) FERRANDEZ Myndie <br>
![alt text](pictureReadme/lyna.png) SLIFI Lyna <br>

