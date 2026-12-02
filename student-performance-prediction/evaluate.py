"""Revised evaluation of supplied academic student classification data."""
from pathlib import Path
import argparse
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import RobustScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

def evaluate(path):
    df = pd.read_csv(path)
    X = df.drop(columns=['Passed', 'Final_Exam_Score', 'Gender'])
    y = df['Passed']
    cat = ['Study_Hours_Group']
    num = [col for col in X if col not in cat]
    preprocess = ColumnTransformer([
        ('numeric', make_pipeline(SimpleImputer(strategy='median'), RobustScaler()), num),
        ('categorical', make_pipeline(SimpleImputer(strategy='most_frequent'), OneHotEncoder(handle_unknown='ignore')), cat),
    ])
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=3, stratify=y)
    models = {'Logistic Regression': LogisticRegression(max_iter=1000, random_state=5),
              'SVM': SVC(probability=True, random_state=5),
              'Decision Tree': DecisionTreeClassifier(random_state=5),
              'Random Forest': RandomForestClassifier(random_state=5)}
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=5)
    rows = []
    for name, model in models.items():
        pipe = make_pipeline(preprocess, model)
        scores = cross_val_score(pipe, X_train, y_train, cv=cv, scoring='accuracy')
        pipe.fit(X_train, y_train)
        pred = pipe.predict(X_test)
        rows.append({'model': name, 'cv_accuracy': scores.mean(),
                     'test_accuracy': accuracy_score(y_test, pred),
                     'test_f1': f1_score(y_test, pred),
                     'test_roc_auc': roc_auc_score(y_test, pipe.predict_proba(X_test)[:,1])})
    return pd.DataFrame(rows)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    results = evaluate(args.csv)
    results.to_csv("evaluation.csv", index=False)
    print(results.to_string(index=False))
