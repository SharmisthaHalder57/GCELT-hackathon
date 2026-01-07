from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

def get_emergency_response(text):
    text = text.lower()

    if "fire" in text:
        return  "Fire detected. Move away immediately. Crawl low under smoke, cover your nose with a cloth, and exit the area safely."
    elif "bleeding" in text or "blood" in text:
        return    "Bleeding detected. Apply firm pressure on the wound using a clean cloth. If bleeding does not stop, keep pressure and seek medical help."
    elif "accident" in text:
        return "Accident detected. Ensure your safety first. Do not move the injured person unless there is danger. Call emergency services immediately."
    elif "faint" in text or "unconscious" in text:
        return "Person appears unconscious. Lay them flat on their back, raise their legs slightly, and check for breathing. Call emergency services if they do not regain consciousness."
    elif "breathing" in text:
        return "Breathing difficulty detected. Help the person sit upright. Loosen tight clothing and ensure fresh air. Seek emergency medical help if breathing does not improve"
    elif "chest pain" in text:
        return "Chest pain detected. Have the person sit down and stay calm. Do not allow physical activity. Call emergency services immediately."
    elif "burn" in text:
        return "Burn detected. Cool area under running water for at least 10 minutes. Do not apply ice or ointments. Cover loosely and seek medical help."
    elif "seizure" in text:
        return "Seizure detected. Clear nearby objects to prevent injury. Do not restrain the person or put anything in their mouth. Call emergency services if the seizure lasts longer than five minutes."
    elif "poison" in text:
        return "Possible poisoning detected. Do not induce vomiting.If the substance is known, inform medical professionals. Seek emergency help immediately"
    else:
        return "Emergency not recognized. Please repeat."

@app.route("/process", methods=["POST"])
def process():
    data = request.get_json()
    text = data.get("text", "")
    response = get_emergency_response(text)
    return jsonify({"response": response})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
