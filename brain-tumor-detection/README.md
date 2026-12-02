# Brain Tumor Detection — YOLOv8

Academic computer vision experiment on annotated brain MRI images. The original notebook explored grayscale images, Gaussian filtering, sharpening, and YOLOv8 fine-tuning. The Python script here is a portable adaptation of those cells.

## Recorded validation results
Original training run, epoch 30:

| Metric | Value |
| --- | ---: |
| Precision | 98.28% |
| Recall | 95.71% |
| mAP@50 | 98.67% |
| mAP@50–95 | 89.41% |

These are recorded validation metrics from the supplied training artifacts, not independent clinical test results. The adapted script has not been retrained.

## Run
Obtain the dataset from [Roboflow Universe: yes tumor v18](https://universe.roboflow.com/braintumorprojectfinal/yes-tumor/dataset/18) and follow its licensing and attribution requirements. Configure local paths in its YOLO dataset YAML.

```bash
pip install -r requirements.txt
python train.py --data dataset/data.yaml --epochs 30
```

Dataset images and model checkpoints are not redistributed here. Detection confidence is not tumor size. Educational prototype only; not a medical diagnostic tool.

## Results preview
![Recorded YOLO validation metrics](results/validation_metrics.svg)

Visualization of previously recorded metrics; not a prediction screenshot or a new training run.
