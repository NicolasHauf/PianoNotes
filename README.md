# PianoNotes

A Python program that converts audio files (music pieces) into piano sheet music using audio processing and note detection.

## Features

- **Audio Processing**: Loads and analyzes audio files using Librosa.
- **Note Detection**: Detects musical notes from audio using onset detection and pitch estimation.
- **Sheet Music Generation**: Outputs sheet music in MusicXML format, compatible with notation software like MuseScore.

## Installation

1. **Clone or download the repository** to your local machine.

2. **Set up a virtual environment** (recommended):
   ```
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

## Usage

Run the program from the command line:

```
python main.py <audio_file> [output_file]
```

- `<audio_file>`: Path to the input audio file (supports formats like WAV, MP3, etc., as long as Librosa can load them).
- `[output_file]`: Optional path for the output MusicXML file. Defaults to `output/sheet.xml`.

### Example

```
python main.py audio/example.wav output/my_sheet.xml
```

The program will process the audio, detect notes, and generate a MusicXML file that can be opened in sheet music software.

## Dependencies

- `librosa`: For audio processing and feature extraction.
- `numpy`: For numerical operations.
- `music21`: For generating MusicXML sheet music.
- `scipy`: For signal processing.
- `matplotlib`: For potential plotting (not used in core functionality).

## Supported Audio Formats

- WAV (recommended for best quality)
- MP3 (works but may have compression artifacts)
- Other formats supported by Librosa (e.g., FLAC).

For optimal results, use lossless formats like WAV.

## Output

- **Format**: MusicXML (.xml)
- **Location**: Saved in the `output/` folder by default.
- **Viewing**: Open the .xml file in notation software like MuseScore, Finale, or Sibelius.

## Project Structure

- `main.py`: Entry point for the program.
- `audio_processor.py`: Handles audio loading and feature extraction.
- `note_detector.py`: Detects notes from audio.
- `sheet_generator.py`: Generates MusicXML from detected notes.
- `requirements.txt`: Lists Python dependencies.
- `audio/`: Folder for input audio files.
- `output/`: Folder for generated sheet music files.

## Notes

- The note detection is basic and works best with monophonic (single-note) audio. Polyphonic music may not be transcribed accurately.
- Tempo is assumed at 120 BPM; durations are approximated.
- For better results, consider preprocessing audio to isolate piano tracks.

## License

This project is open-source. Feel free to contribute or modify.