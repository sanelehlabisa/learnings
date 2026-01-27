
import torch
import torchvision

def create_effnetb2_model(
    num_classes: int=3, seed: int=42
) -> tuple[torch.nn.Module, torch.nn.Module]:
    weights = torchvision.models.EfficientNet_B2_Weights.DEFAULT
    transform = weights.transforms()
    model = torchvision.models.efficientnet_b2(
        weights=weights
    )
    for param in model.features.parameters():
        param.requires_grad=False
    model.classifier = torch.nn.Sequential(
        torch.nn.Dropout(p=0.3, inplace=True),
        torch.nn.Linear(in_features=1408, out_features=num_classes)
    )
    return model, transform
