import gradio as gr

from predire import charger_modele, predire

modele, classes = charger_modele()


def reconnaitre(chemin):
    if chemin is None:
        return "Ajoute une photo de billet.", {}
    message, probas = predire(modele, classes, chemin)
    scores = {}
    for classe, proba in zip(classes, probas):
        nom = f"{int(classe):,} F".replace(",", " ")
        scores[nom] = float(proba)
    return message, scores


demo = gr.Interface(
    fn=reconnaitre,
    inputs=gr.Image(type="filepath", sources=["upload", "webcam"], label="Photo du billet", webcam_options=gr.WebcamOptions(mirror=False)),
    outputs=[
        gr.Textbox(label="Résultat"),
        gr.Label(num_top_classes=5, label="Probabilités par billet"),
    ],
    title="Reconnaissance de billets FCFA",
    description="Dépose ou prends la photo d'un billet BCEAO (500, 1 000, 2 000, 5 000 ou 10 000 F).",
    flagging_mode="never",
)

if __name__ == "__main__":
    demo.launch()