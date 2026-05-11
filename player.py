import subprocess

def play_audio(file_path):
    subprocess.Popen([
        "ffplay",
        "-nodisp",
        "-autoexit",
        file_path
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)