document.addEventListener("DOMContentLoaded", () => {
    const socket = io("http://localhost:5000");
    const recordBox = document.getElementById("recordBox");

    recordBox.addEventListener("click", () => {
        recordBox.innerText = "Bentar ya, lagi dengerin..";
        socket.emit("start_recording");
    });

    socket.on("status_update", (data) => {
        recordBox.innerText = data.status;
    });

    socket.on("record_done", () => {
        window.location.href = "/compare";
    });
});
