# Student Performance Prediction

Academic classification experiment comparing four models on 967 supplied records. The revised evaluation fits its preprocessing inside training folds, excludes final exam scores and gender, and reports a held-out test set.

| Model | Test accuracy | ROC AUC |
| --- | ---: | ---: |
| Logistic Regression | 81.96% | 0.886 |
| SVM | 86.60% | 0.934 |
| Decision Tree | 85.57% | 0.856 |
| Random Forest | 90.21% | 0.952 |

Results are from the revised evaluation of the supplied dataset, not an external validation. Because the supplied features were already transformed, upstream preprocessing leakage cannot be ruled out. The original dataset is withheld because its provenance and redistribution permissions are not documented.

Run with an authorized copy of the original data:
```bash
pip install pandas scikit-learn
python evaluate.py project.csv
```

This is an educational experiment, not a grading or student decision system.

## Results preview
![Recorded model accuracy comparison](results/model_accuracy.svg)

The chart is generated from the published evaluation CSV, not a new model training run.
