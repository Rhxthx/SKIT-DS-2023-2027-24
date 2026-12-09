# CODE 3: FIND AND VERIFY THE CLEANED WILDLIFE DATASET

from pathlib import Path
import yaml

# Expected locations from our earlier project
possible_paths = [
    Path("/content/wildlife_dataset/Animal_Detection_YOLO_Cleaned"),
    Path("/content/Animal_Detection_YOLO_Cleaned"),
    Path("/content/drive/MyDrive/Animal_Detection_YOLO_Cleaned"),
    Path("/content/drive/MyDrive/wildlife_project/data/Animal_Detection_YOLO_Cleaned"),
]

DATASET = None

for path in possible_paths:
    if (path / "data.yaml").exists():
        DATASET = path
        break

if DATASET is None:
    print("Dataset not found in the expected locations.")
    print("We need to upload or extract the cleaned dataset ZIP first.")
else:
    DATA_YAML = DATASET / "data.yaml"

    print("Dataset found:", DATASET)
    print("\ndata.yaml contents:\n")
    print(DATA_YAML.read_text())

    config = yaml.safe_load(DATA_YAML.read_text())

    print("\nNumber of classes:", config.get("nc"))
    print("Class names:", config.get("names"))

    for split in ["train", "val", "test"]:
        split_path = DATASET / config[split]
        print(f"\n{split.upper()} folder:", split_path)
        print("Exists:", split_path.exists())

        if split_path.exists():
            image_count = sum(
                1 for p in split_path.iterdir()
                if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
            )
            print("Images:", image_count)
