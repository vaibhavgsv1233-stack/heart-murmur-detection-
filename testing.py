import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np

# Path to one audio file
file_path = r"C:\Users\WINDOWS 11\OneDrive\Desktop\heart_murmur_p\training\14241_AV.wav"
# Load the audio
signal, sr = librosa.load(file_path, sr=None)

print("Sampling Rate:", sr)
print("Signal Length:", len(signal))

# Plot waveform
plt.figure(figsize=(12,4))
librosa.display.waveshow(signal, sr=sr)

plt.title("Heart Sound Waveform")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")

plt.show()

#################################################################################################

# Create spectrogram
import numpy as np

D = librosa.amplitude_to_db(np.abs(librosa.stft(signal)), ref=np.max)

plt.figure(figsize=(10,4))
librosa.display.specshow(D, sr=sr, x_axis='time', y_axis='log')
plt.colorbar(format='%+2.0f dB')

plt.title("Heart Sound Spectrogram")
plt.show()

###############################################################################################

# Extract MFCC features
mfcc = librosa.feature.mfcc(y=signal, sr=sr, n_mfcc=13)

plt.figure(figsize=(10,4))
librosa.display.specshow(mfcc, x_axis='time')

plt.colorbar()
plt.title("MFCC Features")
plt.show()

###############################################################################################












