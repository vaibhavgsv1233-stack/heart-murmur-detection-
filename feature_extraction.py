import os
import librosa
import numpy as np
import pandas as pd

dataset_path = "training"

data = pd.read_csv("training_data.csv")

print("Unique murmur labels in CSV:", data["Murmurs"].unique())

label_dict = dict(zip(data["Patient_ID"], data["Murmurs"]))

features = []
labels = []

for file in os.listdir(dataset_path):

    if file.endswith(".wav"):

        file_path = os.path.join(dataset_path, file)

        signal, sr = librosa.load(file_path, sr=None)

        mfcc = librosa.feature.mfcc(y=signal, sr=sr, n_mfcc=13)

        mfcc_mean = np.mean(mfcc.T, axis=0)

        patient_id = int(file.split("_")[0])

        label = label_dict.get(patient_id)

        if label == 1:   # Absent
            features.append(mfcc_mean)
            labels.append(0)

        elif label == 2: # Present
            features.append(mfcc_mean)
            labels.append(1)

X = np.array(features)
y = np.array(labels)

print("Total samples:", len(X))
print("Total labels:", len(y))
print("Feature vector shape:", X.shape)

if len(y) > 0:
    print("Example feature:", X[0])
    print("Example label:", y[0])