from music21 import stream, note, tempo

class SheetGenerator:
    def __init__(self, notes):
        self.notes = notes

    def generate_sheet(self, output_file='output/sheet.xml'):
        # Create a music21 stream
        s = stream.Stream()

        # Set tempo (assume 120 BPM)
        s.append(tempo.MetronomeMark(number=120))

        for n in self.notes:
            # Skip notes with invalid pitch or zero duration
            if not (0 <= n['pitch'] <= 127) or n['duration'] <= 0:
                continue

            # Create a note
            music_note = note.Note()
            music_note.pitch.midi = n['pitch']
            # Calculate quarterLength: at 120 BPM, quarter note = 0.5 seconds
            quarter_length = max(0.25, n['duration'] / 0.5)  # Minimum 0.25, quantize roughly
            # Quantize to nearest standard duration
            standard_durations = [0.25, 0.5, 1, 2, 4]
            music_note.duration.quarterLength = min(standard_durations, key=lambda x: abs(x - quarter_length))
            s.append(music_note)

        # Write to MusicXML
        s.write('musicxml', fp=output_file)