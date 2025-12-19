from flask import Flask, render_template, request
from tensorflow.keras.models import load_model
from sklearn.preprocessing import LabelEncoder
import os

from audio_processing import extract_features

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# === Load model ===
MODEL_DIR = "models"

model_cnn = load_model(os.path.join(MODEL_DIR, "chord_attempt_98_fix.h5"))
model_rnn = load_model(os.path.join(MODEL_DIR, "biLSTM_94.h5"))



# === Label Encoder ===
chords = [
    'A','A#','A#+','A#dim','A#m','A+','Adim','Am',
    'B','B+','Bdim','Bm',
    'C','C#','C#+','C#dim','C#m','C+','Cdim','Cm',
    'D','D#','D#+','D#dim','D#m','D+','Ddim','Dm',
    'E','E+','Edim','Em',
    'F','F#','F#+','F#dim','F#m','F+','Fdim','Fm',
    'G','G#','G#+','G#dim','G#m','G+','Gdim','Gm'
]

le = LabelEncoder()
le.fit(chords)

# ================= ROUTES =================

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":

        if "audio" not in request.files:
            return render_template("error.html", message="File tidak ditemukan.")

        file = request.files["audio"]

        if file.filename == "":
            return render_template("error.html", message="Tidak ada file yang dipilih.")

        if not file.filename.endswith(".wav"):
            return render_template("error.html", message="Format harus .wav")

        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        cnn_x, rnn_x = extract_features(filepath)

        pred_cnn = model_cnn.predict(cnn_x)
        pred_rnn = model_rnn.predict(rnn_x)

        result = {
            "cnn": {
                "chord": le.inverse_transform([pred_cnn.argmax()])[0],
                "accuracy": round(float(pred_cnn.max() * 100), 2)
            },
            "rnn": {
                "chord": le.inverse_transform([pred_rnn.argmax()])[0],
                "accuracy": round(float(pred_rnn.max() * 100), 2)
            }
        }

        return render_template("compare.html", result=result)

    return render_template("upload.html")

@app.route("/about")
def about():
    return render_template("about.html")

# ==========================================

if __name__ == "__main__":
    app.run()
