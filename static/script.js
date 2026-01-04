function startListening() {
    document.getElementById("user").innerText = "Listening...";
    document.getElementById("assistant").innerText = "...";

    fetch("/listen")
        .then(res => res.json())
        .then(data => {
            document.getElementById("user").innerText = data.user;
            document.getElementById("assistant").innerText = data.assistant;
        });
}