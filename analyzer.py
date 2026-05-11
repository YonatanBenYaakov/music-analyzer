import librosa
import numpy as np
from collections import Counter

NOTE_NAMES = ["C", "C#", "D", "D#", "E", "F",
              "F#", "G", "G#", "A", "A#", "B"]

DO_RE_MI = {
    "C": "Do", "D": "Re", "E": "Mi",
    "F": "Fa", "G": "Sol", "A": "La", "B": "Ti"
}

def freq_to_note(freq):
    if freq <= 0:
        return None

    midi = int(round(69 + 12 * np.log2(freq / 440.0)))
    note = NOTE_NAMES[midi % 12]
    octave = (midi // 12) - 1

    return f"{DO_RE_MI.get(note[0], note)} ({note}) octave {octave}"


def smooth(notes, window=5):
    result = []

    for i in range(len(notes)):
        chunk = notes[max(0, i-window):i+window]
        most = Counter(chunk).most_common(1)

        if most:
            result.append(most[0][0])

    return result


def analyze_audio(file_path):
    y, sr = librosa.load(file_path, sr=None)

    # יותר יציב מ-piptrack
    f0 = librosa.yin(y, fmin=80, fmax=1000)

    notes = []

    for freq in f0:
        if np.isnan(freq):
            continue

        note = freq_to_note(freq)
        if note:
            notes.append(note)

    return smooth(notes)


def print_notes(notes):
    for n in notes:
        print(n)