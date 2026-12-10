from pathlib import Path
from PIL import Image, ImageOps
from pillow_heif import register_heif_opener

register_heif_opener()

dossier_entree = Path("data_raw")
dossier_sortie = Path("data_jpg")
dossier_sortie.mkdir(exist_ok=True)

extensions = {".heic", ".jpg", ".jpeg", ".png"}
compteur = 0

for fichier in sorted(dossier_entree.iterdir()):
    if fichier.suffix.lower() not in extensions:
        continue
    img = Image.open(fichier)
    img = ImageOps.exif_transpose(img)
    img = img.convert("RGB")
    sortie = dossier_sortie / (fichier.stem + ".jpg")
    img.save(sortie, "JPEG", quality=95)
    compteur += 1

print(f"{compteur} images converties dans {dossier_sortie}")