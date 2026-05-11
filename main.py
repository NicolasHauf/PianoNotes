import sys
from pathlib import Path
from audio_processor import AudioProcessor
from note_detector import NoteDetector
from sheet_generator import SheetGenerator

def main(audio_file, output_file='output/sheet.xml'):
    output_path = Path(output_file)
    if output_path.parent != Path('.') and output_path.parent != Path(''):
        output_path.parent.mkdir(parents=True, exist_ok=True)

    # Process audio
    processor = AudioProcessor(audio_file)
    audio, sr = processor.get_audio()

    # Detect notes
    detector = NoteDetector(audio, sr)
    notes = detector.detect_notes()

    # Generate sheet
    generator = SheetGenerator(notes)
    generator.generate_sheet(str(output_path))
    print(f"Sheet music saved to {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <audio_file> [output_file]")
        sys.exit(1)
    audio_file = sys.argv[1]
    if len(sys.argv) > 2:
        output_file = sys.argv[2]
    else:
        # Generate output file name based on input
        input_path = Path(audio_file)
        output_name = 'sheet{' + input_path.stem + input_path.suffix + '}' + '.xml'
        output_file = f'output/{output_name}'
    main(audio_file, output_file)