# 🚨 S.E.V.A — Smart Emergency Voice Assistant

**S.E.V.A (Smart Emergency Voice Assistant)** is a **free-to-use, browser-based emergency assistance system** designed to support people during the **critical “golden time” before an ambulance or medical help arrives**.
During this short but vital window, taking the **correct first-aid steps** can significantly reduce risks and **save lives**.

S.E.V.A enables users to **speak an emergency situation** and instantly receive **accurate, voice-guided first-aid instructions**, working seamlessly on **both mobile and laptop browsers**.

---

## 🧩 Problem Statement

In medical and accidental emergencies, the **golden time before professional help arrives** is extremely important.
However, during this phase:

* People panic and struggle to think clearly
* Searching online or reading instructions takes time
* Incorrect or delayed actions increase risk and severity

This delay during the golden period can lead to **avoidable complications or loss of life**.

---

## 💡 Solution

S.E.V.A provides a **hands-free, voice-based emergency guidance system** focused on **immediate action during the golden time**.

The system:

* Accepts emergency input through **voice**
* Quickly identifies the emergency type
* Provides **correct first-aid steps**
* Speaks the response aloud for faster understanding
* Works on **mobile and laptop browsers**
* Is accessible anywhere using a **permanent cloud link**

### 🔴 Live Demo (Permanent Link)

🔗 **[https://gcelt-hackathon.onrender.com](https://gcelt-hackathon.onrender.com)**

By reducing reaction time and eliminating the need to read or type, S.E.V.A helps users take the **right action at the right moment**.

---

## ✨ Key Features

* 🎙️ Voice-based emergency input for hands-free use
* 🧠 Emergency recognition for quick golden-time response
  *(Fire, Bleeding, Accident, Fainting, Burns, Seizure, Poisoning, Chest Pain, Breathing issues, etc.)*
* 🔊 Voice-guided first-aid instructions
* 📱 Fully mobile-friendly and browser-based
* 💻 Works on both laptop and mobile browsers
* 🌐 Flask-powered backend logic
* ⚡ Real-time response for time-critical situations
* 🔐 Secure HTTPS cloud deployment

---

## 🛠️ Technologies Used

* **Python**
* **Flask** – Backend framework
* **Web Speech API (Google Speech Recognition)** – Voice-to-text in browser
* **Speech Synthesis API** – Text-to-speech voice guidance
* **HTML, CSS, JavaScript** – Frontend interface
* **Vosk Speech Recognition** – Offline speech recognition (research & experimentation)

---

## 🔍 Google Technology Used

* **Google Speech Recognition (Web Speech API)** is used in the browser to convert real-time voice input into text, enabling fast and reliable emergency detection during the **critical golden period** on both mobile and desktop devices.

---

## 📱 Cross-Platform & Mobile-Friendly Design

S.E.V.A is designed to be **instantly accessible** during emergencies without installing any app.

### How golden-time support is achieved:

* Voice input is captured using the **browser’s Web Speech API**
* Emergency text is sent to the Flask backend
* The backend determines the correct first-aid response
* Instructions are spoken aloud using **browser-based Text-to-Speech**

This ensures:

* Faster response during emergencies
* Minimal user interaction
* Smooth performance on **Android mobile browsers and laptops**

---

## 🏗️ System Architecture

```
📱 Browser (Mobile / Laptop)
   ↓
Web Speech API (Speech-to-Text)
   ↓
Flask Backend (Emergency Logic)
   ↓
JSON Response
   ↓
Browser Speech Synthesis (Voice Output)
```

This architecture is optimized for **low latency**, ensuring critical guidance is delivered during the **golden time window**.

---

## 📁 Project Structure

```
GCELT-hackathon/
│
├── emergency_assistant.py
├── requirements.txt
├── LICENSE
├── .gitignore
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    └── index.html
```

---

## ▶️ How to Run the Project Locally

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/SharmisthaHalder57/GCELT-hackathon.git
cd GCELT-hackathon
```

---

### 2️⃣ Create & Activate Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Run the Application

```bash
python emergency_assistant.py
```

---

### 5️⃣ Access via Browser

* Local: `http://localhost:10000`
* Cloud (Permanent):
  🔗 **[https://gcelt-hackathon.onrender.com](https://gcelt-hackathon.onrender.com)**

---

## 🎤 Sample Voice Commands

* “Fire”
* “Bleeding”
* “Accident”
* “Faint”
* “Chest pain”
* “Burn”
* “Breathing problem”
* “Seizure”
* “Poison”

---

## 🚀 Future Enhancements

* Multilingual support (Hindi and regional languages)
* Automatic emergency calling
* Google Maps integration for nearby hospitals
* Location-based emergency response
* Offline-capable mobile app version

---

## 👩‍💻 Developed By

### 🧑‍💼 Team Leader & Core Contributor

**Sharmistha Halder**

*Role:* Team Leader, Backend Development, End-to-End Cloud Deployment (Render), System Architecture & Integration

---

### 👩‍💻 Contributors

* **Fiza Tasnim**

  *Role:* Frontend Development, UI Support, Backend Research (Vosk Model)

* **Divya Mondal**

  *Role:* Research, Documentation & Feature Ideation

* **Srineeja Bhowmick**

  *Role:* Testing, Debugging & Feature Validation

---

## 📜 License

This project is licensed under the **MIT License**.
Free to use, modify, and distribute with proper attribution.

---
