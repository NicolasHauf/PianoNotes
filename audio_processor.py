import librosa
import numpy as np

class AudioProcessor:
    def __init__(self, file_path):
        self.file_path = file_path
        self.audio, self.sr = librosa.load(file_path, sr=None)

    def get_audio(self):
        return self.audio, self.sr

    def extract_features(self):
        # Extract chroma features for note detection
        chroma = librosa.feature.chroma_stft(y=self.audio, sr=self.sr)
        return chroma