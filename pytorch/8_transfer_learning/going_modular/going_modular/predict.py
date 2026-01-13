
import torch
import argparse
import torchvision
from pathlib import Path
from model_builder import TinyVGG
from data_setup import create_data_loaders

parser = argparse.ArgumentParser(description="A script that predicts an input image using a torch model.")
parser.add_argument("filename", type=str, help="Input image filename.")

args = parser.parse_args()
filename: Path = Path(args.filename)

train_dir = "data/pizza_steak_sushi/train"
test_dir = "data/pizza_steak_sushi/test"

_, _, class_names = create_data_loaders(train_dir, test_dir, None, batch_size=64)


image = torchvision.io.read_image(filename)
float32_image = image.type(dtype=torch.float32) / 255.0
float32_resized_image = torchvision.transforms.Resize(size=(64, 64))(float32_image)
float32_resized_batched_image = float32_resized_image.unsqueeze(dim=0)

loaded_model = TinyVGG(in_size=3, hidden_size=10, out_size=3)

loaded_model.load_state_dict(torch.load("models/05_going_modular_cell_mode_tinyvgg_model.pth"))
loaded_model.eval()
with torch.inference_mode():
    logits = loaded_model(float32_resized_batched_image)
    probabilities = logits.softmax(dim=1)
    class_indexes = probabilities.argmax(dim=1)
    classes = class_names[class_indexes]
    print("Model Input Shape:", float32_resized_batched_image.shape)
    print("Model Output Shape:", logits.shape)
    print("Model Output Logits:", logits)
    print("Model Output Probabilities:", probabilities)
    print("Model Output Class Indexes:", class_indexes)
    print("Model Output Class:", classes)
