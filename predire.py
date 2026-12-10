import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

import sys
import json
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image, ImageOps
from pillow_heif import register_heif_opener

register_heif_opener()

DOSSIER = Path(__file__).parent
MODELE = DOSSIER / "models" / "modele_billets.keras"
CLASSES = DOSSIER / "models" / "classes.json"
TAILLE_IMAGE = (224, 224)
SEUIL = 0.70


def charger_modele():
    modele = tf.keras.models.load_model(MODELE)
    with open(CLASSES) as f:
        classes = json.load(f)
    return modele, classes


def charger_image(chemin):
    img = Image.open(chemin)
    img = ImageOps.exif_transpose(img)
    img = img.convert("RGB")
    tableau = np.array(img, dtype="float32")
    tableau = tf.image.resize_with_pad(tableau, TAILLE_IMAGE[0], TAILLE_IMAGE[1])
    return tf.expand_dims(tableau, 0)


def predire(modele, classes, chemin):
    probas = modele.predict(charger_image(chemin), verbose=0)[0]
    indice = int(np.argmax(probas))
    confiance = float(probas[indice])

    if confiance < SEUIL:
        message = f"Reprends la photo (confiance trop faible : {confiance:.0%})"
    else:
        valeur = f"{int(classes[indice]):,}".replace(",", " ")
        message = f"Billet de {valeur} F (confiance : {confiance:.0%})"
    return message, probas


def main():
    if len(sys.argv) != 2:
        print("Utilisation : python predire.py photo.jpg")
        sys.exit(1)

    chemin = Path(sys.argv[1])
    if not chemin.exists():
        print(f"Fichier introuvable : {chemin}")
        sys.exit(1)

    modele, classes = charger_modele()
    message, _ = predire(modele, classes, chemin)
    print(message)


if __name__ == "__main__":
    main()