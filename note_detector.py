import librosa
import numpy as np
from scipy.signal import find_peaks

class NoteDetector:
    def __init__(self, audio, sr):
        self.audio = audio
        self.sr = sr

    def detect_notes(self):
        # Detect onsets
        onset_frames = librosa.onset.onset_detect(y=self.audio, sr=self.sr, units='frames')
        onset_times = librosa.frames_to_time(onset_frames, sr=self.sr)

        # Estimate pitches
        pitches, magnitudes = librosa.piptrack(y=self.audio, sr=self.sr)

        notes = []
        for i, onset in enumerate(onset_frames):
            # Get pitch at onset
            pitch_idx = np.argmax(magnitudes[:, onset])
            pitch = pitches[pitch_idx, onset]
            if pitch > 0:
                # Convert to MIDI note
                midi_note = librosa.hz_to_midi(pitch)
                # Estimate duration (to next onset or end)
                if i < len(onset_frames) - 1:
                    duration = onset_times[i+1] - onset_times[i]
                else:
                    duration = len(self.audio) / self.sr - onset_times[i]
                notes.append({
                    'pitch': int(round(midi_note)),
                    'start_time': onset_times[i],
                    'duration': duration
                })

        return notes