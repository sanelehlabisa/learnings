
import torch
import torchvision

import gradio as gr
import os

from .model import create_effnetb2_model
from timeit import default_timer as timer



class_names = ["pizza", "steak", "sushi"]

effnetb2, effnetb2_transform = create_effnetb2_model(
    num_classes=len(class_names)
)

effnetb2.load_state_dict(torch.load(f="09_pretrained_effnetb2_feature_extractor_pizza_steak_sushi_20_percent.pth", map_location=torch.device("cpu")))


def predict(img: torch.Tensor) -> tuple[dict, float]:
    start_time = timer()
    img = effnetb2_transform(img).unsqueeze(dim=0)
    effnetb2.eval()
    with torch.inference_mode():
        pred_probs = torch.softmax(
            effnetb2(img), dim=1
        )
    pred_probs_dict = {class_names[i]: float(pred_probs[0][i]) for i in range(len(class_names))}
    end_time = timer()
    pred_time = round(end_time-start_time, 4)
    return pred_probs_dict, pred_time


examples_list = [["examples/" + example ] for example in os.listdir("examples")]


title = "Food Vision Mini 🍕🥩🍣"
description = "An Efficient Network B2 feature extractor Computer Vision Food Classification Model"
article = "Created by Sanele Hlabisa"

demo = gr.Interface(
    fn=predict, 
    inputs=gr.Image(type="pil"), 
    outputs=[
        gr.Label(num_top_classes=3, label="Predictions"),
        gr.Number(label="Prediction time (s)")
    ],
    examples=examples_list,
    title=title,
    description=description,
    article=article
)
demo.launch(debug=True, share=True)
