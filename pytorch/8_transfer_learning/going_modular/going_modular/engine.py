
"""Containes model training functions."""

import torch
import tqdm

def train_step(model: torch.nn.Module, data_loader: torch.utils.data.DataLoader, optimizer: torch.optim.Optimizer, loss_fn: torch.nn.Module, device: torch.device="cpu") -> tuple[float, float]:
    loss, accuracy = 0.0, 0.0
    model.train()
    for X, y in data_loader:
        X, y = X.to(device), y.to(device)
        y_logits = model(X)
        y_probs = torch.softmax(y_logits, dim=1)
        y_classes = torch.argmax(y_probs, dim=1)
        batch_loss = loss_fn(y_logits, y)
        loss += batch_loss.item()
        batch_accuracy = (y_classes == y).sum() / len(y_classes)
        accuracy += batch_accuracy.item()

        optimizer.zero_grad()
        batch_loss.backward()
        optimizer.step()

    loss /= len(data_loader)
    accuracy /= len(data_loader)
    return (loss, accuracy)

def test_step(model: torch.nn.Module, data_loader: torch.utils.data.DataLoader, loss_fn: torch.nn.Module, device: torch.device = "cpu") -> tuple[float, float]:
    loss, accuracy = 0.0, 0.0
    model.eval()
    with torch.inference_mode():
        for X, y in data_loader:
            X, y = X.to(device), y.to(device)
            y_logits = model(X)
            y_props = torch.softmax(y_logits, dim=1)
            y_classes = torch.argmax(y_props, dim=1)
            bacth_loss = loss_fn(y_logits, y)
            loss += bacth_loss.item()
            batch_accuracy = (y_classes == y).sum() / len(y_classes)
            accuracy += batch_accuracy.item()


    loss /= len(data_loader)
    accuracy /= len(data_loader)
    return (loss, accuracy)

def train(model: torch.nn.Module, train_data_loader: torch.utils.data.DataLoader, test_data_loader: torch.utils.data.DataLoader, optimizer: torch.optim.Optimizer, loss_fn: torch.nn.Module = torch.nn.CrossEntropyLoss, epochs: int=8, device: torch.device="cpu") -> dict[str, list[float]]:
    results = {
        "train_loss": [], 
        "train_accuracy": [],
        "test_loss": [], 
        "test_accuracy": []
    }

    for epoch in tqdm.tqdm(range(epochs)):
        train_loss, train_accuracy = train_step(model, train_data_loader, optimizer, loss_fn, device)
        test_loss, test_accuracy = test_step(model, test_data_loader, loss_fn, device)

        results["train_loss"].append(train_loss)
        results["train_accuracy"].append(train_accuracy)
        results["test_loss"].append(test_loss)
        results["test_accuracy"].append(test_accuracy)

        print(f"Epoch: {epoch}/{epochs} | Train Loss: {train_loss:.4f} | Train Accuracy: {train_accuracy:.2f} | Test Loss: {test_loss:.4f} | Test Accuracy: {test_accuracy:.2f}")

    return results
