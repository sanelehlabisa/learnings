
import torch
from torch import nn
from torchvision import transforms

from model_builder import TinyVGG
from utils import save_model
from engine import train
from data_setup import create_data_loaders

# Set random seeds
torch.manual_seed(42) 
torch.cuda.manual_seed(42)

device = "cuda" if torch.cuda.is_available() else "cpu"

# Set number of epochs
NUM_EPOCHS = 5
BATCH_SIZE = 32
HIDDEN_SIZE = 8
LEARNING_RATE = 1e-3

train_dir = "data/pizza_steak_sushi/train"
test_dir = "data/pizza_steak_sushi/test"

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
