# Brain Tumor Detection — YOLOv8

Academic computer vision coursework using annotated MRI images. The [full Jupyter Notebook](Brain_Tumor_Detection.ipynb) preserves the original preprocessing, training and evaluation code sequence, with configurable paths and a corrected RGB-to-gray conversion. A results-review section and optional prediction example were added.

## Method
- Load and inspect the MRI image.
- Convert to grayscale, inspect the intensity histogram, apply Gaussian blur and sharpening for visual exploration.
- Fine-tune YOLOv8n for 30 epochs at 640 pixels using the annotated dataset. The preprocessing demonstrations are separate from the YOLO training pipeline.
- Evaluate bounding-box detections on the validation split.

## Recorded results

The original training run evaluated 214 validation images and 218 instances. Final epoch:

| Metric | Value |
| --- | ---: |
| Precision | 98.28% |
| Recall | 95.71% |
| mAP@50 | 98.67% |
| mAP@50–95 | 89.41% |

![Recorded validation curves](results/training_curves.svg)

[Original recorded training CSV (30 epochs)](results/training_results.csv)

![Recorded final validation metrics](results/validation_metrics.svg)

## Run

Install dependencies from [requirements.txt](requirements.txt), obtain an authorized copy of the [original dataset](https://universe.roboflow.com/braintumorprojectfinal/yes-tumor/dataset/18), and configure its data.yaml for the local dataset paths. Open the notebook from this project directory in Jupyter. The results-review cells can run independently without retraining; install pandas if needed. Training requires suitable compute and network access to download YOLO weights.

The published notebook was adapted from the original source; original embedded MRI images, personal machine paths, weights and dataset files are not redistributed. Results are from the original recorded validation run, not independent clinical testing. The adapted notebook has not been rerun end-to-end. Detection confidence does not measure tumor size. Educational prototype only.
