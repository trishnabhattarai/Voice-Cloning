from pyannote.audio import Pipeline
from pathlib import Path
project_root= Path(r"C:\Users\NIST COMPUTER\Desktop\voice cloning")
print("Loading speaker diarization model...")

pipeline = Pipeline.from_pretrained(
    "pyannote/speaker-diarization-3.1",
    token=True
)

if pipeline is None:
    raise RuntimeError("Model could not be loaded!")

print("Speaker diarization model loaded successfully!")
audio_file= project_root / "audio" /"1.wav"
diarization= pipeline(str(audio_file))
print(diarization)