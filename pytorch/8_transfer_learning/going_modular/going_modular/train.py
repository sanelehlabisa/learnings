
import torch
from torch import nn
from torchvision import transforms

from model_builder import TinyVGG
from utils import save_model
from engine import train
from data_setup import create_data_loaders

import argparse

# Set random seeds
torch.manual_seed(42) 
torch.cuda.manual_seed(42)

parser = argparse.ArgumentParser(description="A scripty for training a simple CNN torchvision model using argparse to set hyperparameters.")
parser.add_argument("--train_dir", type=str, help="Train dataset directory.")
parser.add_argument("--test_dir", type=str, help="Test dataset directory.")
parser.add_argument("--learning_rate", type=float, help="Model parameters update step.")
parser.add_argument("--batch_size", type=int, help="Number of sumples per batch.")
parser.add_argument("--num_epochs", type=int, help="Number of training steps.")
parser.add_argument("--hidden_size", type=int, help="Number of kernels per CNN hidden layer.")

device = "cuda" if torch.cuda.is_available() else "cpu"

args = parser.parse_args()

# Set number of epochs
NUM_EPOCHS = args.num_epochs or 5 
BATCH_SIZE = args.batch_size or 32
HIDDEN_SIZE = args.hidden_size or 8
LEARNING_RATE = args.learning_rate or 1e-3

train_dir = args.train_dir or "data/pizza_steak_sushi/train"
test_dir = args.test_dir or "data/pizza_steak_sushi/test"

data_transform = transforms.Compose([
    transforms.Resize(size=(64, 64)), 
    transforms.ToTensor()
])

train_dataloader, test_dataloader, class_names = create_data_loaders(train_dir, test_dir, data_transform, batch_size=BATCH_SIZE)

# Recreate an instance of TinyVGG
model_0 = TinyVGG(in_size=3, # number of color channels (3 for RGB) 
                  hidden_size=10, 
                  out_size=len(class_names)).to(device)

# Setup loss function and optimizer
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(params=model_0.parameters(), lr=0.001)

# Start the timer
from timeit import default_timer as timer 
start_time = timer()

# Train model_0 
model_0_results = train(model=model_0, 
                        train_data_loader=train_dataloader,
                        test_data_loader=test_dataloader,
                        optimizer=optimizer,
                        loss_fn=loss_fn, 
                        epochs=NUM_EPOCHS,
                        device=device)

# End the timer and print out how long it took
end_time = timer()
print(f"[INFO] Total training time: {end_time-start_time:.3f} seconds")

# Save the model
save_model(model=model_0,
           target_dir="models",
           model_name="05_going_modular_cell_mode_tinyvgg_model.pth")
