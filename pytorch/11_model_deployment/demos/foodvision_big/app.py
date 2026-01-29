
import os
import torch
import torchvision
import gradio as gr

from model import create_effnetb2
from timeit import default_timer as timer

with open("class_names.txt") as f:
    class_names = [
        class_name.strip() for class_name in f.readlines()
    ]

effnetb2, effnetb2_transform = create_effnetb2(num_classes=len(class_names))

effnetb2.load_state_dict(torch.load(f="09_pretrained_effnetb2_feature_extractor_food101_20_percent.pth", map_location=torch.device("cpu")))

def predict(img) -> tuple[dict, float]:
    """Transforms and performs a prediction on img and returns prediction and time taken.
    """
    # Start the timer
    start_time = timer()

    # Transform the target image and add a batch dimension
    img = effnetb2_transform(img).unsqueeze(0)

    # Put model into evaluation mode and turn on inference mode
    effnetb2.eval()
    with torch.inference_mode():
        # Pass the transformed image through the model and turn the prediction logits into prediction probabilities
        pred_probs = torch.softmax(effnetb2(img), dim=1)

    # Create a prediction label and prediction probability dictionary for each prediction class (this is the required format for Gradio's output parameter)
    pred_labels_and_probs = {class_names[i]: float(pred_probs[0][i]) for i in range(len(class_names))}

    # Calculate the prediction time
    pred_time = round(timer() - start_time, 5)

    # Return the prediction dictionary and prediction time 
    return pred_labels_and_probs, pred_time


title = "Food Vision Big 🍗🍩🍠🍔"
description = "An Efficient Network B2 feature extractor Computer Vision Food Classification Model for Food 101 Dataset."
article = "Created by Sanele Hlabisa"

demo = gr.Interface(
    fn=predict, 
    inputs=gr.Image(type="pil"), 
    outputs=[
        gr.Label(num_top_classes=5, label="Predictions"),
        gr.Number(label="Prediction time (s)")
    ],
    examples=examples_list,
    title=title,
    description=description,
    article=article
)
demo.launch(debug=True, share=True)
