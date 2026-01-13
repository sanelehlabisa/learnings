
import os
import zipfile
import requests
from pathlib import Path

def get_data(data_path: Path=Path("data/"), image_path: Path = Path("data/pizza_steak_sushi")) -> None:
    # If the image folder doesn't exist, download it and prepare it... 
    if image_path.is_dir():
        print(f"{image_path} directory exists.")
    else:
        print(f"Did not find {image_path} directory, creating one...")
        image_path.mkdir(parents=True, exist_ok=True)

    # Download pizza, steak, sushi data
    zip_file_path = data_path / "pizza_steak_sushi.zip"
    if not zip_file_path.is_file():
        with open(zip_file_path, "wb") as f:
            request = requests.get("https://github.com/mrdbourke/pytorch-deep-learning/raw/main/data/pizza_steak_sushi.zip")
            print("Downloading pizza, steak, sushi data...")
            f.write(request.content)

    # Unzip pizza, steak, sushi data
    with zipfile.ZipFile(zip_file_path, "r") as zip_ref:
        print("Unzipping pizza, steak, sushi data...") 
        zip_ref.extractall(image_path)

    # Remove zip file
    os.remove(zip_file_path)
    return

if __name__ == "__main__":
    get_data()
