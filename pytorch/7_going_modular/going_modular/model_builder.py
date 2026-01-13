"""
Contains PyTorch model code to instantiate a TinyVGG model from CNN Explainer website. 
"""

import torch
class TinyVGG(torch.nn.Module):
    def __init__(self, in_size: int=3, hidden_size: int=8, out_size=3) -> None:
        """
        Model architecture copying TinyVGG from CNN Explainer
        """
        super().__init__()
        self.conv_block_1 = torch.nn.Sequential(
            torch.nn.Conv2d(
                in_channels=in_size, 
                out_channels=hidden_size, 
                kernel_size=3, 
                stride=1, 
                padding=0
            ),
            torch.nn.ReLU(),
            torch.nn.Conv2d(
                in_channels=hidden_size, 
                out_channels=hidden_size, 
                kernel_size=3, 
                stride=1, 
                padding=0
            ),
            torch.nn.ReLU(),
            torch.nn.MaxPool2d(
                kernel_size=2,
                stride=2
            )
        )
        self.conv_block_2 = torch.nn.Sequential(
            torch.nn.Conv2d(
                in_channels=hidden_size, 
                out_channels=hidden_size, 
                kernel_size=3, 
                stride=1, 
                padding=0
            ),
            torch.nn.ReLU(),
            torch.nn.Conv2d(
                in_channels=hidden_size, 
                out_channels=hidden_size, 
                kernel_size=3, 
                stride=1, 
                padding=0
            ),
            torch.nn.ReLU(),
            torch.nn.MaxPool2d(
                kernel_size=2,
                stride=2
            )
        )
        self.classifier = torch.nn.Sequential(
            torch.nn.Flatten(), 
            torch.nn.Linear(
                in_features=13 * 13 * hidden_size, 
                out_features=out_size
            )
        )

    def forward(self, x):
        x = self.conv_block_1(x)
        #print("conv_block_1 shape:", x.shape)

        x = self.conv_block_2(x)
        #print("conv_block_2 shape:", x.shape)

        x = self.classifier(x)
        #print("classifier shape:", x.shape)

        return x
