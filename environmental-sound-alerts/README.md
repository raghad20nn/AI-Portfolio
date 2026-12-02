# Environmental Sound Alerts

An academic accessibility prototype that converts five-second environmental audio clips into visual alerts, with Arabic labels and icons for selected sounds.

## Method
- ESC-50: 2,000 recordings, 50 classes.
- Mono audio resampled to 16 kHz; log-Mel spectrograms.
- TensorFlow/Keras convolutional neural network.
- Folds 1–3 for training (1,200), fold 4 for validation (400), fold 5 for testing (400).

## Recorded evaluation
The supplied notebook recorded 56% accuracy on its held-out test fold. This is a research prototype, not a reliable safety-alert system. The optional microphone/upload cells require Google Colab; the original upload cell recorded an error. Outputs were cleared for privacy; the recorded metric was not independently reproduced.

## Run
Open [the notebook](Environmental_Sound_Alerts.ipynb) in Google Colab and execute the cells in order. It downloads ESC-50 and trains the model. Dataset: [ESC-50](https://github.com/karolpiczak/ESC-50); follow its licensing terms. Audio files are not redistributed here.
