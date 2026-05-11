import os
import subprocess

def separate_audio(file_path):
    output_dir = "separated"
    os.makedirs(output_dir, exist_ok=True)

    env = os.environ.copy()
    env["PATH"] += r";C:\ffmpeg\bin"

    subprocess.run([
        "demucs",
        "-n", "htdemucs",
        "-o", output_dir,
        file_path
    ], check=True, env=env)

    # למצוא תיקייה אמיתית
    for root, dirs, files in os.walk(output_dir):
        if "vocals.wav" in files:
            return root

    return output_dir