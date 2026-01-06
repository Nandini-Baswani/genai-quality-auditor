import os
import librosa
import soundfile as sf
from tqdm import tqdm

INPUT_DIR = "UserLibri/audio_data/test-clean"
OUTPUT_DIR = "processed_audio"

os.makedirs(OUTPUT_DIR, exist_ok=True)

for root, dirs, files in os.walk(INPUT_DIR):
    for file in tqdm(files):
        if file.endswith(".flac") or file.endswith(".wav"):
            in_path = os.path.join(root, file)

            audio, sr = librosa.load(in_path, sr=16000)
            audio = audio / max(abs(audio))

            out_name = file.replace(".flac", ".wav")
            out_path = os.path.join(OUTPUT_DIR, out_name)

            sf.write(out_path, audio, 16000)

print("✅ Audio preprocessing completed!")
