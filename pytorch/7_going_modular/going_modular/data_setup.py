"""
Contains functionality for creating PyTorch DataLoader's for image classification data.
"""

import os
import torch
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

NUM_WORKERS = os.cpu_count()

def create_data_loaders(
    train_dir: str, test_dir: str, transform: transforms.Compose, batch_size: int, num_workers: int = NUM_WORKERS 
):
    """Creates training and testing data loader

    Takes in a training and testinf directory and turns them into
    PyTorch Datasets and then into DataLoaders.

    Args:
        train_dir: Path to training directory.
        test_dir: Path to testing directory.
        transform: Torchvision transforms to perform on training and testing data.
        batch_size: Number of samples per batch in each of the DataLoaders.
        num_workers: An integer number of workers per DataLoader.

    Returns:
        A tuple (training_data_loader, test_data_loader, class_names)

    Example usage:
        training_data_loader, testing_data_loader, class_names = create_data_loaders(
            train_dir=path/to/test_dir, 
            test_dir=path/to/test_dir, 
            train_transform=None, 
            batch_size=32, 
            num_workers=4

        )
    """
    train_dataset = datasets.ImageFolder(
        root=train_dir, transform=transform
    )
    test_dataset = datasets.ImageFolder(
        root=test_dir, transform=transform
    )
    class_names = train_dataset.classes
    train_data_loader = torch.utils.data.DataLoader(
        dataset=train_dataset, batch_size=batch_size, shuffle=True, num_workers=num_workers, pin_memory=True
    )
    test_data_loader = torch.utils.data.DataLoader(
        dataset=test_dataset, batch_size=batch_size, shuffle=False, num_workers=num_workers, pin_memory=True
    )
    return train_data_loader, test_data_loader, class_names
