function startListening() {
    const SpeechRecognition =
        window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        alert("Speech Recognition not supported on this browser. Please use Chrome.");
        return;
    }

    const recognition = new SpeechRecognition();

    recognition.lang = "en-US";
    recognition.continuous = false;
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    document.getElementById("user").innerText = "Listening...";
    document.getElementById("assistant").innerText = "Please speak clearly...";

    recognition.start();

    recognition.onstart = function () {
        console.log("Speech recognition started");
    };

    recognition.onresult = function (event) {
        const text = event.results[0][0].transcript;
        console.log("Recognized:", text);

        document.getElementById("user").innerText = text;

        fetch("/process", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text: text })
        })
        .then(res => res.json())
        .then(data => {
            document.getElementById("assistant").innerText = data.response;

            // 🔊 Speak response on mobile
            const utterance = new SpeechSynthesisUtterance(data.response);
            window.speechSynthesis.speak(utterance);
        });
    };

    recognition.onerror = function (event) {
        console.error("Speech recognition error:", event.error);

        document.getElementById("assistant").innerText =
            "Mic error. Please allow microphone access and try again.";
    };

    recognition.onend = function () {
        console.log("Speech recognition ended");
    };
}