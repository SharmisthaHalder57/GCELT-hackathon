# 🚨 Smart Emergency Voice Assistant

A Python-based Smart Emergency Voice Assistant that listens to user voice input and provides immediate first-aid and emergency response instructions.  
Built using Flask and Google Speech Recognition as part of an **Open Innovation Hackathon**.

---

## 🧩 Problem Statement
During emergency situations, people often panic and are unable to quickly search for correct first-aid steps or emergency actions. Delays and misinformation can worsen the situation and lead to serious consequences.

---

## 💡 Solution
The Smart Emergency Voice Assistant provides a hands-free, voice-based solution that:
- Listens to the user's voice
- Identifies the type of emergency
- Responds immediately with step-by-step emergency instructions
- Speaks the response aloud for quick action

This reduces response time and helps users take the right action during critical moments.

---

## ✨ Key Features
- 🎙️ Voice-based emergency detection  
- 🧠 Emergency type recognition (Fire, Bleeding, Fainting, Accident)  
- 🔊 Text-to-Speech emergency instructions  
- 🌐 Flask-based backend  
- ⚡ Real-time response system  

---

## 🛠️ Technologies Used
- **Python**
- **Flask** – Backend framework
- **Google Speech Recognition API** – Voice-to-text conversion
- **pyttsx3** – Text-to-Speech
- **HTML, CSS, JavaScript** – Frontend interface

---

## 🔍 Google Technology Used
- **Google Speech Recognition API** is used to accurately convert real-time voice input into text, enabling reliable and fast emergency detection.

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

````

## ▶️ How to Run the Project 
Follow the steps below to set up and run the project locally.


### 1️⃣ Clone the Repository
```bash
git clone https://github.com/SharmisthaHalder57/GCELT-hackathon.git
cd GCELT-hackathon
````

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

> ⚠️ If `pyaudio` installation fails on Windows:

```bash
pip install pipwin
pipwin install pyaudio
```

---

### 4️⃣ Run the Application

```bash
python emergency_assistant.py
```

Open browser:

```
http://127.0.0.1:5000/
```

---


## 🎤 Sample Voice Commands

* “There is a fire”
* “Someone is bleeding”
* “A person fainted”
* “Road accident happened”

---


## 🚀 Future Enhancements

* Multilingual support (Hindi and regional languages)
* Automatic emergency calling
* Location sharing using Google Maps API
* Mobile application version
* AI-based severity analysis

---


## 👩‍💻 Developed By

### 🧑‍💼 Team Leader & Contributor
- **Sharmistha Halder**  
  *Role:* Team Leader, Backend Development, Project Design & Integration  

### 👩‍💻 Contributors

-   **Fiza Tasnim**
-   *Role:* Frontend Development & UI Support  

- **Divya Mondal** 
  *Role:* Research, Documentation & Feature Ideation  

- **Srineeja Bhowmick**  
  *Role:* Testing, Debugging & Feature Validation  

---



## 📜 License

This project is licensed under the **MIT License**.
You are free to use, modify, and distribute this project with proper attribution.

```
