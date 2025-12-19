import numpy as np
import librosa
from scipy.ndimage import median_filter

def normalize_zscore(feature):
    return (feature - np.mean(feature)) / (np.std(feature) + 1e-8)

def extract_features(audio_path, sr=22050, duration=4, n_mfcc=50):
    y, _ = librosa.load(audio_path, sr=sr, mono=True)

    # normalize
    if np.max(np.abs(y)) > 0:
        y = y / np.max(np.abs(y))

    target_len = sr * duration
    if len(y) < target_len:
        y = np.pad(y, (0, target_len - len(y)))
    else:
        y = y[:target_len]

    y = librosa.effects.preemphasis(y)

    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=n_mfcc)
    mfcc = normalize_zscore(mfcc)

    delta = librosa.feature.delta(mfcc)
    delta2 = librosa.feature.delta(mfcc, order=2)

    mfcc = median_filter(mfcc, size=3)
    delta = median_filter(delta, size=3)
    delta2 = median_filter(delta2, size=3)

    features = np.dstack([mfcc, delta, delta2])  # (50, time, 3)

    # CNN input
    cnn_input = np.expand_dims(features, axis=0)

    # RNN input → (time, 150)
    rnn_input = features.reshape(features.shape[1], -1)
    rnn_input = np.expand_dims(rnn_input, axis=0)

    return cnn_input, rnn_input
