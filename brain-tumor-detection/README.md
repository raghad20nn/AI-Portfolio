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

The published notebook was adapted from the original source; personal machine paths, weights and the full dataset are not redistributed. Results are from the original recorded validation run, not independent clinical testing. The adapted notebook has not been rerun end-to-end. Detection confidence does not measure tumor size. Educational prototype only.

## Original evaluation outputs

These are resized copies of the original YOLO training artifacts from `yolov8_finetune-3`.

![Original training results](results/original_results.png)

![Original confusion matrix](results/original_confusion_matrix.png)

[Normalized confusion matrix](results/original_confusion_matrix_normalized.png) · [Precision–recall curve](results/original_BoxPR_curve.png) · [F1 curve](results/original_BoxF1_curve.png)

### Example model predictions

![Original validation predictions, cropped first row](results/original_validation_predictions.jpg)

Cropped/resized from the original validation prediction montage. Boxes and scores are the model's own outputs, including possible errors; the example is not proof of a positive tumor diagnosis. Dataset: [yes tumor v18](https://universe.roboflow.com/braintumorprojectfinal/yes-tumor/dataset/18), provided by a Roboflow user, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), as specified in the supplied dataset README and YAML. This preview is modified by cropping and resizing.
