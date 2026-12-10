# Résultats

## En résumé

| Mesure | Résultat |
| --- | --- |
| Bonnes réponses sur la validation (30 photos) | 83 % |
| Bonnes réponses sur le test (50 photos jamais vues) | 64 % |
| Bonnes réponses sur le test avec le seuil de 70 % | 81 %, avec 46 % de photos à reprendre |

## Le modèle

J'ai utilisé **MobileNetV2**, pré-entraîné sur ImageNet. Avec seulement 30 photos par billet, un réseau construit de zéro aurait appris les images par cœur. MobileNetV2 sait déjà reconnaître des formes, des textures et des couleurs, il est léger, tourne sans carte graphique et a été conçu pour les téléphones.

L'entraînement se fait en deux temps :

1. MobileNetV2 est gelé, et seule la couche finale apprend (6 405 paramètres), pendant 40 époques au maximum.
2. Fine-tuning : les 30 dernières couches sont dégelées (1,5 million de paramètres) et réentraînées avec un pas d'apprentissage 100 fois plus petit.

Quelques choix importants :

- **Augmentation des données** : rotation dans tous les sens, zoom, décalage, luminosité et contraste. Je n'ai pas utilisé de retournement miroir, car un billet vu dans un miroir n'existe pas dans la réalité.
- **Images non déformées** : chaque photo est ramenée en 224 × 224 en ajoutant des bandes noires, au lieu d'être écrasée. Les chiffres imprimés, qui distinguent les billets, gardent ainsi leurs proportions.
- **Arrêt précoce** : l'entraînement s'arrête quand l'erreur de validation ne s'améliore plus pendant 8 époques, et le meilleur modèle est conservé.

## Courbes d'apprentissage

![Courbes d'apprentissage](results/courbes_entrainement.png)

Après la première phase, le modèle atteint environ 87 % de bonnes réponses sur l'entraînement et 73 % sur la validation. Le fine-tuning fait ensuite monter la validation à environ 83 %.

## Évaluation sur le jeu de test

![Matrice de confusion du test](results/matrice_confusion_test.png)

| Billet | Bonnes réponses |
| --- | --- |
| 500 F | 8 sur 10 |
| 1 000 F | 8 sur 10 |
| 5 000 F | 8 sur 10 |
| 2 000 F | 4 sur 10 |
| 10 000 F | 4 sur 10 |
| **Total** | **32 sur 50 (64 %)** |

Les billets de 500, 1 000 et 5 000 F sont bien reconnus. Les billets de 2 000 et 10 000 F restent plus difficiles. L'écart avec la validation (83 %) vient surtout des conditions de prise de vue : toutes les photos de test ont été prises lors d'une seule séance, sur un fond clair uni qu'on ne retrouve presque pas dans l'entraînement.

## Le seuil « Reprends la photo »

| Seuil | Test : photos à reprendre | Test : bonnes réponses parmi les autres |
| --- | --- | --- |
| aucun | 0 % | 64 % |
| 60 % | 30 % | 74 % |
| **70 %** | **46 %** | **81 %** |
| 80 % | 62 % | 89 % |

J'ai choisi le seuil sur la validation, et non sur le test. À 70 %, la validation atteint 95 % de bonnes réponses en ne faisant reprendre que 27 % des photos, et monter à 80 % n'améliore plus l'exactitude. Pour reconnaître de l'argent, je préfère que l'application redemande une photo plutôt qu'elle annonce une mauvaise valeur.

## Trois erreurs expliquées

![Trois erreurs](results/trois_erreurs.png)

J'ai analysé les trois erreurs commises avec le plus de confiance, celles que même le seuil de 70 % laisse passer.

- **Un 500 F pris pour un 2 000 F (88 %)** : la photo est floue et le billet, pris de très près, remplit tout le cadre avec les bords coupés. Sans chiffres lisibles, il ne reste que la mise en page du recto, la même sur tous les billets BCEAO.
- **Un 2 000 F pris pour un 500 F (80 %)** : le billet est petit, au milieu d'un grand fond blanc. Réduit à 224 × 224 pixels, il ne fait plus qu'une centaine de pixels de haut, et le chiffre devient illisible.
- **Un 10 000 F pris pour un 5 000 F (79 %)** : le verso du 10 000 F est dominé par des oiseaux verts dans un décor de végétation, alors que le 5 000 F est un billet entièrement vert. Le chiffre « 10 000 », qui permettrait de trancher, est petit et un peu flou.

Le modèle est donc sensible au cadrage, au flou et à la couleur dominante du billet.

## Évolution du modèle

| Version | Changement | Validation | Test |
| --- | --- | --- | --- |
| V1 | MobileNetV2 et fine-tuning, 80 photos d'entraînement | 70 % | non mesuré |
| V2 | Images non déformées (bandes noires) | 70 % | 60 % |
| V3 | 50 photos de plus, prises en journée, billet bien cadré | 83 % | 64 % |

Après avoir vu les résultats de la V2 sur le test, j'ai ajouté des photos prises dans des conditions proches de l'usage réel. Le test a donc servi deux fois, ce qui rend le score final un peu optimiste.

Une première évaluation donnait 56 % à cause d'une erreur de rangement : le dossier de test du 10 000 F contenait en réalité les photos du 5 000 F. C'est en relisant la liste des erreurs, avec le nom de chaque fichier, que je l'ai repérée.

## Limites

- Peu de données : 30 photos d'entraînement par billet.
- Un seul exemplaire de chaque billet, photographié avec un seul téléphone.
- Une validation de 30 images seulement, donc des scores assez irréguliers.
- Des photos de test toutes prises lors d'une même séance, sur un même fond.

## Pistes d'amélioration

- Photographier plusieurs exemplaires de chaque billet, avec plusieurs téléphones et dans plus de lieux.
- Varier davantage les cadrages, du billet en gros plan au billet lointain.
- Travailler avec une résolution plus grande que 224 × 224 pour mieux lire les chiffres.
- Comparer avec un petit réseau construit de zéro, pour mesurer l'apport du transfer learning.
- Visualiser les zones de l'image qui guident la décision du modèle (Grad-CAM), pour vérifier qu'il regarde bien le billet et non le fond.