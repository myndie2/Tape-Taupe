![alt text](bordereaupolytech.png)

# Description du projet  

Nous souhaitons créer un jeu vidéo de type "Tape Taupe". 

Le joueur sera face à un ordinateur et devant lui, une grille composée de 3 ArUco sera posée sur une table. Cette grille sera filmée par une webcam, capable de détecter lorsqu’un ArUco est caché. 

Sur l’écran de l’ordinateur, une grille de 3 cases s’affichera. Une taupe apparaîtra aléatoirement dans l'une des cases (suite à un appui de la touche Q). Cette case correspondra à l’une des positions des ArUco sur la grille physique face au joueur. Le joueur devra cacher l'ArUco concerné à l’aide d’un marteau ou de sa main pour éliminer la taupe, sur la grille réelle un marteau apparait sur la case frappée. A chaque coup son score augmentera de 10 points. Une fois tapée, la taupe restera affichée brièvement dans un état de "mort.

Toutefois, le joueur devra faire attention à ne pas cacher le mauvais ArUco. S’il se trompe, il perdra une de ses 3 vies. 

# Difficulté et bonus  

En guise de défi supplémentaire, le joueur devra taper un certain nombre de taupes dans un temps limité (permettant ainsi de calculer un de ces statistique). Ce temps pourra être accéléré ou ralenti en fonction du niveau de difficulté, permettant ainsi d’introduire différents paliers de jeu. 

Si nous disposons de temps supplémentaire, un bonus intéressant serait d’ajouter un mode multijoueur. Dans ce mode, deux joueurs s’affronteraient : le plus rapide à cacher le bon ArUco remporterait les points. 

De plus, nous souhaiterons ajouter un bruit à chaque fois que la taupe est tapée.

# Illustration de l'Interface attendu pour un joueur

![alt text](interfacecompletef.png)

# Types utilisés

- Classe `Timer` : La classe Timer permettant de gérer le chronomètre du jeu et de calculer la vitesse moyenne du joueur qui servira aux statistiques de celui-ci.<br>
- Classe `GridPlayer` : La classe GridPlayer quin permet de gerer la grille de aruco sur la table du joueur. Elle verifie qu' un seul et UNIQUE aruco est caché sinon on enleve une vie.<br>
- Classe `Player` : La classe Player permet de gérer les actions d'un joueur: Ajouter des points, réduire le nombre de vies, gérer l'action du joueur lorsqu'il cache un ArUco,incrémenter le nombre de taupes, calculer les statistiques du joueur à la fin du jeu.<br>
- Classe `MultiJoueur` : La classe multiJoueur permet de gérer plusiuers joueurs en meme temps dans la version bonus.<br>
- Classe `MoleGrid` : La classe MoleGrid permet de gérer les actions sur la grille de Taupe qui apparait donc sur l'écran de l'ordinateur.<br>
- Classe `Interface` : La classe permettant de gérer l'interface graphique du jeu.<br>
- Classe `Camera` : La classe permettant de gérer l'aspect techniqie de la caméra et de détecter les marqueurs ArUco.<br>

# Liste des Fonctionnalité Et Specifications
![alt text](ListeFonctionnalitéEtSpecification.jpg)

# Bibliotheque utilisé

-cv2 représente openCV <br>
-np représente numpy <br>
-time <br>
