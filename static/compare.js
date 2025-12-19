document.addEventListener("DOMContentLoaded", () => {
    const socket = io("http://localhost:5000");

    const cnnChord = document.getElementById("cnn-chord");
    const cnnAcc = document.getElementById("cnn-acc");
    const rnnChord = document.getElementById("rnn-chord");
    const rnnAcc = document.getElementById("rnn-acc");

    // ⬅ Ambil hasil terakhir saat halaman dibuka
    fetch("/get_predictions")
        .then(res => res.json())
        .then(data => {
            if (data.cnn && data.rnn) {
                cnnChord.innerText = data.cnn.chord;
                cnnAcc.innerText = data.cnn.accuracy + "%";
                rnnChord.innerText = data.rnn.chord;
                rnnAcc.innerText = data.rnn.accuracy + "%";
            }
        });

    // ⬅ Update real-time jika server kirim ulang
    socket.on("compare_results", (data) => {
        cnnChord.innerText = data.cnn.chord;
        cnnAcc.innerText = data.cnn.accuracy + "%";
        rnnChord.innerText = data.rnn.chord;
        rnnAcc.innerText = data.rnn.accuracy + "%";
    });
});
