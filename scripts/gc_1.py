# CODE 1: CONNECT GOOGLE DRIVE AND CREATE PROJECT FOLDERS

from google.colab import drive
from pathlib import Path

# Connect Google Drive
drive.mount("/content/drive")

# Create permanent project folders
PROJECT = Path("/content/drive/MyDrive/wildlife_project")

FOLDERS = {
    "scripts": PROJECT / "scripts",
    "models": PROJECT / "models",
    "outputs": PROJECT / "outputs",
    "backups": PROJECT / "backups",
    "data": PROJECT / "data",
}

for folder in FOLDERS.values():
    folder.mkdir(parents=True, exist_ok=True)

print("Google Drive connected!")
print("\nProject folder:", PROJECT)

for name, folder in FOLDERS.items():
    print(f"{name}: {folder} | Exists: {folder.exists()}")