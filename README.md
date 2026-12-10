# Reconnaissance de billets FCFA

Ce projet reconnaît un billet de la BCEAO (500, 1 000, 2 000, 5 000 ou 10 000 F) à partir d'une photo prise au téléphone. Si le modèle n'est pas assez sûr de lui, il répond « Reprends la photo » plutôt que de risquer une mauvaise réponse.

Je l'ai réalisé dans le cadre du test pratique de recrutement des stagiaires Ingénieurs IA de QuanTech.

**Résultats en bref :** 64 % de bonnes réponses sur 50 photos de test jamais vues, et 81 % lorsque le seuil de confiance de 70 % est appliqué. Le détail est dans [RESULTATS.md](RESULTATS.md).

## Comment ça marche

1. Les photos de l'iPhone (format HEIC) sont converties en JPEG, avec correction de l'orientation.
2. Un modèle MobileNetV2, déjà entraîné sur ImageNet, est adapté aux billets par transfer learning, puis par fine-tuning de ses 30 dernières couches.
3. Pour une nouvelle photo, le modèle donne une probabilité pour chaque billet. Si la plus haute dépasse 70 %, il affiche la valeur du billet, sinon il demande une nouvelle photo.

## Installation

Le projet a été développé avec **Python 3.12** sous Windows. TensorFlow ne prend pas encore officiellement en charge Python 3.14.

Le projet a aussi été testé avec succès sur une installation neuve sous Linux avec Python 3.13.

```
git clone https://github.com/miezansam/reconnaissance-billets-fcfa.git
cd reconnaissance-billets-fcfa
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Sous Linux ou macOS, l'activation se fait avec `source venv/bin/activate`.

## Utilisation

**Reconnaître un billet sur une photo :**

```
python predire.py photo.jpg
```

Exemples de sortie :

```
Billet de 5 000 F (confiance : 96%)
Reprends la photo (confiance trop faible : 46%)
```

Le script accepte les photos JPEG, PNG et HEIC (format de l'iPhone).

**Page web (bonus) :**

![Page web Gradio](results/page_gradio.jpeg)

```
python app.py
```

Puis ouvrir http://127.0.0.1:7860 dans le navigateur. On peut déposer une photo ou utiliser la webcam, et la page affiche le résultat avec les probabilités pour chaque billet.

## Structure du projet

```
reconnaissance-billets-fcfa/
├── convertir.py              conversion des photos HEIC en JPEG
├── predire.py                prédiction en ligne de commande
├── app.py                    page web Gradio (bonus)
├── notebooks/
│   └── entrainement.ipynb    entraînement, évaluation et analyse, commentés étape par étape
├── models/
│   ├── modele_billets.keras  modèle entraîné
│   └── classes.json          ordre des classes du modèle
├── results/                  courbes, matrices de confusion, erreurs analysées
├── requirements.txt
├── README.md
└── RESULTATS.md
```

## Les données

J'ai pris moi-même toutes les photos, avec un iPhone :

- **150 photos d'entraînement** (30 par billet) : 20 le soir sous des lampes, sur quatre fonds différents, puis 10 en journée, billet bien cadré ;
- **50 photos de test** (10 par billet), prises lors d'une autre séance, à la lumière du jour, et jamais utilisées pour l'entraînement.

Les photos ne sont pas incluses dans le dépôt, à cause de leur poids. Pour réentraîner le modèle, il faut les ranger ainsi, un dossier par billet :

```
data/
├── train/   500/  1000/  2000/  5000/  10000/
└── test/    500/  1000/  2000/  5000/  10000/
```

Le script `convertir.py` convertit un dossier de photos HEIC en JPEG :

```
python convertir.py dossier_des_photos_heic data/train/500
```

## Auteur

YAO Miézan Sam William, étudiant en Master 2 DATA-IA à l'Université Polytechnique de Bingerville (Côte d'Ivoire).