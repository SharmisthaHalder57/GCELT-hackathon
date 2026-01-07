from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

def get_emergency_response(text):
    text = text.lower()

    if "fire" in text:
        return "Fire detected. Move away immediately. Crawl low and exit safely."
    elif "bleeding" in text or "blood" in text:
        return "Bleeding detected. Apply firm pressure using a clean cloth."
    elif "accident" in text:
        return "Accident detected. Do not move injured person. Call emergency services."
    elif "faint" in text or "unconscious" in text:
        return "Person unconscious. Lay flat, raise legs, and check breathing."
    elif "breathing" in text:
        return "Breathing difficulty detected. Sit upright and seek help."
    elif "chest pain" in text:
        return "Chest pain detected. Keep person calm and call emergency services."
    elif "burn" in text:
        return "Burn detected. Cool area under running water for 10 minutes."
    elif "seizure" in text:
        return "Seizure detected. Clear nearby objects. Do not restrain."
    elif "poison" in text:
        return "Possible poisoning detected. Do not induce vomiting."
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
