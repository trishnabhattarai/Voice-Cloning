from pathlib import Path
import subprocess
project_root = Path(r"C:\Users\NIST COMPUTER\Desktop\voice cloning")

video_path= project_root / "video"
audio_path= project_root / "audio"
ffmpeg_exe = r"C:\Users\NIST COMPUTER\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"
for item in video_path.iterdir():
    extension = item.suffix
    extension= extension.lower()
    if extension == ".mp4":
        output_audio = audio_path / f"{item.stem}.wav"
        command=[
            ffmpeg_exe,
            "-i", str(item),
            "-vn",
            "-map", "0:a:0",
            "-c:a","pcm_s16le",
            str(output_audio)
        ]
        subprocess.run(command, check= True)
        print("Audio extraction completed!")
        print("Saved at:", audio_path)
