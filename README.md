# 🚨 Smart Emergency Voice Assistant

A **Mobile-Friendly Smart Emergency Voice Assistant** that enables users to speak an emergency situation and instantly receive first-aid and emergency guidance.  
The system is designed to work seamlessly on **mobile browsers** and was developed as part of an **Open Innovation Hackathon**.

---

## 🧩 Problem Statement

During emergency situations, people often panic and are unable to quickly search for correct first-aid steps or emergency actions.  
Typing, reading, and deciding under stress causes delays, which can worsen the situation and lead to serious consequences.

---

## 💡 Solution

The Smart Emergency Voice Assistant provides a **hands-free, voice-based solution** that:

- Captures emergency input through **voice**
- Identifies the type of emergency
- Provides **instant first-aid instructions**
- Speaks the response aloud for quick action
- Works smoothly on **mobile browsers**
- Can be accessed remotely using **ngrok**

This significantly reduces response time and helps users take the right action during critical moments.

---

## ✨ Key Features

- 🎙️ Voice-based emergency detection  
- 🧠 Emergency type recognition (Fire, Bleeding, Accident, Fainting, Burns, Seizure, Poisoning, Chest Pain, etc.)  
- 🔊 Text-to-Speech emergency instructions  
- 📱 Fully mobile-friendly web interface  
- 🌐 Flask-based backend  
- ⚡ Real-time response system  
- 🔐 Secure mobile access using **ngrok (HTTPS)**  

---

## 🛠️ Technologies Used

- **Python**
- **Flask** – Backend framework
- **Google Speech Recognition (Browser Web Speech API)** – Voice-to-text on mobile
- **Speech Synthesis API** – Text-to-speech output on mobile
- **HTML, CSS, JavaScript** – Frontend interface
- **ngrok** – Secure tunneling for mobile access
- **Vosk Speech Recognition** – Offline voice recognition

---

## 🔍 Google Technology Used

- **Google Speech Recognition (Web Speech API)** is used in the browser to accurately convert real-time voice input into text, enabling reliable emergency detection on mobile devices.

---

## 📱 Mobile-Friendly Implementation

This project is fully **mobile compatible** and works directly inside a mobile browser.

### How mobile support is achieved:
- Voice input is captured using the **browser’s Web Speech API**
- Emergency text is sent to the Flask backend
- The backend processes the emergency and returns a response
- The response is spoken aloud using **browser-based Text-to-Speech**

This design ensures:
- No device-level microphone access issues
- Smooth performance on Android mobile browsers

---

## 🌐 ngrok Integration (For Mobile Access)

During development and demonstration, **ngrok** is used to expose the local Flask server securely to the internet.

### Why ngrok?
- Enables **HTTPS**, which is required for browser speech recognition
- Allows access on mobile devices without Wi-Fi limitations
- Ideal for live testing

### Using ngrok:
```bash
ngrok http 5000
````

The generated HTTPS URL is opened in the mobile browser to use the application with full voice support.

---

## 🏗️ System Architecture

```
📱 Mobile Browser
   ↓
Web Speech API (Speech-to-Text)
   ↓
Flask Backend (Emergency Logic)
   ↓
JSON Response
   ↓
Mobile Browser (Text-to-Speech Output)
```

This architecture ensures full mobile usability and low latency.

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

## ▶️ How to Run the Project

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/SharmisthaHalder57/GCELT-hackathon.git
cd GCELT-hackathon
```

---

### 2️⃣ Create and Activate Virtual Environment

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

### 5️⃣ Mobile Access (Available)

```bash
ngrok http 5000
```

Open the generated **HTTPS ngrok URL** on your mobile browser.

---

## 🎤 Sample Voice Commands

* “Fire”
* “Bleeding”
* “Accident”
* “Faint”
* “Chest pain”
* “Burn”
* “Breathing”
* "Seizure"
* "Poison"

---

## 🚀 Future Enhancements

* Multilingual support (Hindi and regional languages)
* Automatic emergency calling
* Google Maps integration for nearby hospitals and emergency location
* Cloud deployment (replace ngrok)
* Mobile app version (Offline)

---

## 👩‍💻 Developed By

### 🧑‍💼 Team Leader & Contributor

* **Sharmistha Halder**
  *Role:* Team Leader, Backend Development, System Architecture & Integration

### 👩‍💻 Contributors

* **Fiza Tasnim**
  *Role:* Frontend Development, UI Support, Backend(Open source- Vosk Model)

* **Divya Mondal**
  *Role:* Research, Documentation & Feature Ideation

* **Srineeja Bhowmick**
  *Role:* Testing, Debugging & Feature Validation

---

## 📜 License

This project is licensed under the **MIT License**.
You are free to use, modify, and distribute this project with proper attribution.

```
