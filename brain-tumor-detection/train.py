"""Portable adaptation of the supplied academic YOLOv8 MRI notebook."""
from pathlib import Path
import argparse
import cv2
import numpy as np
import matplotlib.pyplot as plt
import torch
from ultralytics import YOLO

def preview(image_path):
    image = cv2.imread(str(image_path))
    if image is None:
        raise ValueError(f"Cannot read {image_path}")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (15, 15), 0)
    kernel = np.array([[-1,-1,-1],[-1,9,-1],[-1,-1,-1]])
    sharpened = cv2.filter2D(gray, -1, kernel)
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    for ax, img, label in zip(axes, [gray, blurred, sharpened], ["Original", "Blurred", "Sharpened"]):
        ax.imshow(img, cmap="gray")
        ax.set_title(label)
        ax.axis("off")
    fig.tight_layout()
    fig.savefig("preprocessing_preview.png")
    plt.close(fig)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, required=True, help="YOLO dataset YAML")
    parser.add_argument("--sample", type=Path, help="Optional MRI preview")
    parser.add_argument("--epochs", type=int, default=30)
    args = parser.parse_args()
    if args.sample:
        preview(args.sample)
    device = 0 if torch.cuda.is_available() else "cpu"
    model = YOLO("yolov8n.pt")
    model.train(data=str(args.data.resolve()), epochs=args.epochs, imgsz=640,
                device=device, project="brain_tumor_runs", name="yolov8_finetune")
    best = Path(model.trainer.best)
    metrics = YOLO(str(best)).val(data=str(args.data.resolve()), device=device)
    print(f"mAP@50: {metrics.box.map50:.4f}")
    print(f"mAP@50–95: {metrics.box.map:.4f}")

if __name__ == "__main__":
    main()
