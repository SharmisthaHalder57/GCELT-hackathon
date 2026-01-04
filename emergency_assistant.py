from flask import Flask, render_template, jsonify
import sounddevice as sd
import queue
import json
import pyttsx3
from vosk import Model, KaldiRecognizer

app = Flask(__name__)

# Load English speech model
model = Model("vosk-model-small-en-us-0.15")

@app.route("/")
def index():
    return render_template("index.html")

def speak(text):
    # Create a new engine each time (stable)
    engine = pyttsx3.init("sapi5")
    engine.setProperty("rate", 150)
    engine.setProperty("volume", 1.0)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

@app.route("/listen")
def listen():
    q = queue.Queue()
    recognizer = KaldiRecognizer(model, 16000)

    def callback(indata, frames, time, status):
        q.put(bytes(indata))

    text = ""

    with sd.RawInputStream(
        samplerate=16000,
        blocksize=8000,
        dtype="int16",
        channels=1,
        callback=callback
    ):
        while True:
            data = q.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "")
                break

    if not text:
        response = "I could not hear you. Please repeat."
        speak(response)
        return jsonify({
            "user": "No speech detected",
            "assistant": response
        })

    response = "Emergency not recognized."

    # 🔥 FIRE
    if "fire" in text:
        response = (
            "Fire detected. Move away immediately. "
            "Crawl low under smoke, cover your nose with a cloth, "
            "and exit the area safely."
        )

    # 🩸 BLEEDING
    elif "bleeding" in text or "blood" in text:
        response = (
            "Bleeding detected. Apply firm pressure on the wound using a clean cloth. "
            "If bleeding does not stop, keep pressure and seek medical help."
        )

    # 🚗 ACCIDENT
    elif "accident" in text or "crash" in text:
        response = (
            "Accident detected. Ensure your safety first. "
            "Do not move the injured person unless there is danger. "
            "Call emergency services immediately."
        )

    # 😵 UNCONSCIOUS / FAINT
    elif "faint" in text or "unconscious" in text:
        response = (
            "Person appears unconscious. Lay them flat on their back, "
            "raise their legs slightly, and check for breathing. "
            "Call emergency services if they do not regain consciousness."
        )

    # 😮‍💨 BREATHING ISSUE
    elif "breathing" in text or "breath" in text or "suffocation" in text or "breathing problem" in text:
        response = (
            "Breathing difficulty detected. Help the person sit upright. "
            "Loosen tight clothing and ensure fresh air. "
            "Seek emergency medical help if breathing does not improve."
        )

    # ❤️ CHEST PAIN
    elif "chest pain" in text:
        response = (
            "Chest pain detected. Have the person sit down and stay calm. "
            "Do not allow physical activity. "
            "Call emergency services immediately."
        )

    # 🔥 BURNS
    elif "burn" in text or "flame exposure" in text:
        response = (
            "Burn injury detected. Cool the burned area under clean running water "
            "for at least 10 minutes. Do not apply ice or ointments. "
            "Cover loosely and seek medical help."
        )

    # ⚡ SEIZURE
    elif "seizure" in text or "fits" in text:
        response = (
            "Seizure detected. Clear nearby objects to prevent injury. "
            "Do not restrain the person or put anything in their mouth. "
            "Call emergency services if the seizure lasts longer than five minutes."
        )

    # ☠️ POISONING
    elif "poison" in text or "poisoning" in text:
        response = (
            "Possible poisoning detected. Do not induce vomiting. "
            "If the substance is known, inform medical professionals. "
            "Seek emergency help immediately."
        )

    speak(response)

    return jsonify({
        "user": text,
        "assistant": response
    })

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)