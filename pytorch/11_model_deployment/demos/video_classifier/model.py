
import torch
import torchvision

def create_r3d_18(num_classes: int=400) -> tuple[torch.nn.Module, torchvision.transforms.Compose]:
    weights = torchvision.models.video.R3D_18_Weights.DEFAULT
    transform = weights.transforms()
    model = torchvision.models.video.r3d_18(
        weights=weights
    )
    for param in model.parameters():
        param.requires_grad = False
    model.fc = torch.nn.Linear(in_features=512, out_features=num_classes, bias=True)
    return model, transform
