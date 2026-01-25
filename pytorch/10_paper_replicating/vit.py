
import torch

class PatchEmbedding(torch.nn.Module):
    def __init__(self, in_channels: int=3, patch_size: int=16, embedding_dim: int=768):
        super().__init__()
        self.patch_size = patch_size
        self.conv = torch.nn.Conv2d(
            in_channels=in_channels, out_channels=embedding_dim, kernel_size=patch_size, stride=patch_size, padding=0
        )
        self.flatten = torch.nn.Flatten(start_dim=2, end_dim=3)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        assert x.shape[-1] % self.patch_size == 0, f"Input image size must be divisible by patch_size, image shape: {x.shape[-1]}, patch size: {self.patch_size}"
        return self.flatten(
            self.conv(x)
        ).permute(0, 2, 1)


class ViT(torch.nn.Module):
    def __init__(self, image_size: int=224, in_channels: int=3, patch_size: int =16, num_transformer_layers: int=12, embedding_dimension: int=768, mlp_size: int=3072, num_heads: int=12, atten_dropout: float =0, mlp_dropout: float=0.1, embedding_dropout: float=0.1, num_classes: int=3):
        super().__init__()
        assert image_size % patch_size == 0, f"Image size must be divisible by patch size, image size: {image_size}, pathch size: {patch_size}"
        self.num_patches = (image_size * image_size) // patch_size ** 2
        self.class_embedding = torch.nn.Parameter(
            data=torch.randn(size=(1, 1, embedding_dimension)),
            requires_grad=True
        )
        self.position_embedding = torch.nn.Parameter(
            data=torch.randn(size=(1, self.num_patches+1, embedding_dimension))
        )
        self.embedding_dropout = torch.nn.Dropout(p=embedding_dropout)
        self.patch_embedding = PatchEmbedding(
            in_channels=in_channels, patch_size=patch_size, embedding_dim=embedding_dimension
        )
        self.transformer_encoder_block = torch.nn.TransformerEncoder(
            encoder_layer=torch.nn.TransformerEncoderLayer(
                d_model=embedding_dimension, nhead=num_heads, dim_feedforward=mlp_size, dropout=mlp_dropout, batch_first=True
            ),
            num_layers=num_transformer_layers
        )
        self.classifier = torch.nn.Sequential(
            torch.nn.LayerNorm(normalized_shape=embedding_dimension),
            torch.nn.Linear(in_features=embedding_dimension, out_features=num_classes)
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        batch_size = x.shape[0]
        class_token = self.class_embedding.expand(batch_size, -1, -1)
        x = self.patch_embedding(x)
        x = torch.cat(tensors=(class_token, x), dim=1)
        x = self.position_embedding + x
        x = self.embedding_dropout(x)
        x = self.transformer_encoder_block(x)
        x = self.classifier(x[:, 0])
        return x
