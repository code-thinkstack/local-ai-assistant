import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
import threading

SAMPLE_RATE = 16000


def record_audio():
    """
    Press ENTER to start recording
    Press ENTER again to stop recording
    Returns: input.wav
    """

    input("🎤 Press ENTER to start recording...")

    print("🔴 Recording...")
    print("⏹️  Press ENTER again to stop recording")

    recording = []
    stop_recording = threading.Event()

    def callback(indata, frames, time, status):
        if status:
            print(status)

        recording.append(indata.copy())

    stream = sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        callback=callback
    )

    stream.start()

    input()

    stop_recording.set()

    stream.stop()
    stream.close()

    audio_data = np.concatenate(recording, axis=0)

    filename = "input.wav"

    write(
        filename,
        SAMPLE_RATE,
        audio_data
    )

    print("✅ Recording saved")

    return filename


if __name__ == "__main__":
    file = record_audio()
    print(f"Saved: {file}")