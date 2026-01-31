
import os
import torch
import torchvision
import gradio as gr

from model import create_r3d_18
from timeit import default_timer as timer

with open("class_names.txt") as f:
    class_names = [
        class_name.strip() for class_name in f.readlines()
    ]

r3d_18, r3d_18_transform = create_r3d_18(num_classes=len(class_names))

r3d_18.load_state_dict(torch.load(f="r3d_18.pth", map_location=torch.device("cpu")))

import torchvision.io as io

import torch
import torchvision.io as io
from timeit import default_timer as timer

FRAMES_PER_CLIP = 16  # must match training

def predict(video_path):
    start_time = timer()

    # 1. Load video: (T, H, W, C)
    video, _, _ = io.read_video(video_path, pts_unit="sec")
    video = video.float() / 255.0

    T = video.shape[0]
    clips = []

    # 2. Clip into fixed-size chunks
    for start in range(0, T, FRAMES_PER_CLIP):
        clip = video[start:start + FRAMES_PER_CLIP]

        # 3. Pad if too short
        if clip.shape[0] < FRAMES_PER_CLIP:
            pad_len = FRAMES_PER_CLIP - clip.shape[0]
            pad = clip[-1:].repeat(pad_len, 1, 1, 1)
            clip = torch.cat([clip, pad], dim=0)

        clips.append(clip)

    probs_all = []

    r3d_18.eval()
    with torch.inference_mode():
        for clip in clips:
            # 4. IMPORTANT: transform expects (T,H,W,C)
            clip = r3d_18_transform(clip.permute(0, 3, 1, 2))   # → (C, T, H, W)
            clip = clip.unsqueeze(0)        # → (1, C, T, H, W)

            logits = r3d_18(clip)
            probs = torch.softmax(logits, dim=1)
            probs_all.append(probs)

    # 5. Average predictions across clips
    avg_probs = torch.mean(torch.cat(probs_all, dim=0), dim=0)

    result = {
        class_names[i]: float(avg_probs[i])
        for i in range(len(class_names))
    }

    return result, round(timer() - start_time, 5)




title = "Video Classifier 🧏‍♂️ 🏃 🧎‍➡️ 🕺"
description = "A 3 Dimentions ResNet Computer Vision Video Classification Model for Kinetics Dataset."
article = "Created by Sanele Hlabisa (Computer Engineer)"

demo = gr.Interface(
    fn=predict,
    inputs="video",
    outputs=[
        gr.Label(num_top_classes=5),
        gr.Number(label="Prediction time (s)")
    ],
    examples=os.listdir("examples"),
)

demo.launch(
    debug=True
)
