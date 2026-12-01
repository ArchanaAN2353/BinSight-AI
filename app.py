from flask import Flask, render_template, request, jsonify, redirect, session
from tensorflow.keras.models import load_model
import shutil
from urllib.request import urlopen
import numpy as np
import cv2
import base64
import json
import os
import uuid
import hashlib

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-this")
# -----------------------------
# USER STORAGE
# -----------------------------
USERS_FILE = os.environ.get("USERS_FILE", "users.json")

if os.path.exists(USERS_FILE):
    with open(USERS_FILE, "r") as f:
        users = json.load(f)
else:
    users = {}

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def save_users():
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

# -----------------------------
# LOAD MODEL FROM HUGGING FACE
# -----------------------------

MODEL_URL = os.environ.get(
    "MODEL_URL",
    "https://huggingface.co/ArchanaNagaraj/binsight-ai-waste-classifier/resolve/main/waste_model_4class.h5"
)

MODEL_PATH = os.environ.get("MODEL_PATH", "waste_model_4class.h5")

# Download model if it is not available locally
if not os.path.exists(MODEL_PATH):

    print("Downloading BinSight AI model from Hugging Face...")

    os.makedirs(os.path.dirname(os.path.abspath(MODEL_PATH)), exist_ok=True)

    temp_path = MODEL_PATH + ".part"

    try:
        with urlopen(MODEL_URL, timeout=180) as response:
            with open(temp_path, "wb") as file:
                shutil.copyfileobj(response, file)

        os.replace(temp_path, MODEL_PATH)

        print("Model downloaded successfully!")

    except Exception as e:

        if os.path.exists(temp_path):
            os.remove(temp_path)

        raise RuntimeError(
            f"Failed to download model from Hugging Face: {e}"
        )

# Load trained model
model = load_model(MODEL_PATH, compile=False)

model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

print("BinSight AI model loaded successfully!")


# -----------------------------
# LOAD CLASSES
# -----------------------------
with open("classes.json", "r") as f:
    class_indices = json.load(f)

classes = {int(v): k for k, v in class_indices.items()}

# -----------------------------
# NOT-WASTE HANDLING
# -----------------------------
# If the model has a "not_waste" class (after retraining), it is used directly.
# Otherwise any prediction below this confidence is treated as not waste.
NOT_WASTE_LABEL = "not_waste"
CONFIDENCE_THRESHOLD = float(os.environ.get("WASTE_CONFIDENCE_THRESHOLD", "0.90"))

# -----------------------------
# TIPS
# -----------------------------
tips = {
    "biodegradable": "🌱 Use for composting",
    "recyclable": "♻️ Send to recycling center",
    "non_recyclable": "🚫 Dispose in general waste",
    "hazardous": "⚠️ Requires special disposal facility"
}

# -----------------------------
# SEVERITY MAP
# -----------------------------
severity_map = {
    "biodegradable": "low",
    "recyclable": "low",
    "non_recyclable": "medium",
    "hazardous": "high"
}

# -----------------------------
# UI COLOR MAP
# -----------------------------
color_map = {
    "biodegradable": "#4CAF50",
    "recyclable": "#2196F3",
    "hazardous": "#e53935",
    "non_recyclable": "#616161",
    NOT_WASTE_LABEL: "#9E9E9E"
}

# -----------------------------
# HISTORY (per user)
# -----------------------------
HISTORY_FILE = os.environ.get("HISTORY_FILE", "history.json")

if os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE, "r") as f:
        history = json.load(f)
else:
    history = {}

def save_history():
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

def get_user_history(user):

    if user not in history:

        history[user] = {
            "biodegradable": [],
            "recyclable": [],
            "non_recyclable": [],
            "hazardous": []
        }

    return history[user]

def not_waste_response(confidence):

    return {
        "prediction": NOT_WASTE_LABEL,
        "clean_prediction": "not a waste item",
        "confidence": confidence,
        "tip": "This does not look like a waste item. Please upload a photo of the waste.",
        "severity": "none",
        "card_color": color_map[NOT_WASTE_LABEL],
        "is_waste": False
    }

# -----------------------------
# LOGIN
# -----------------------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]

        password = hash_password(request.form["password"])

        if username in users and users[username] == password:

            session["user"] = username

            return redirect("/")

        return "Invalid credentials ❌"

    return render_template("login.html")

# -----------------------------
# SIGNUP
# -----------------------------
@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        username = request.form["username"]

        password = hash_password(request.form["password"])

        if username in users:
            return "User already exists ❌"

        users[username] = password

        save_users()

        return redirect("/login")

    return render_template("signup.html")

# -----------------------------
# LOGOUT
# -----------------------------
@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect("/login")

# -----------------------------
# HOME
# -----------------------------
@app.route("/")
def home():

    if "user" not in session:
        return redirect("/login")

    return render_template("index.html")

# -----------------------------
# PREDICT
# -----------------------------
@app.route("/predict", methods=["POST"])
def predict():

    if "user" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    user = session["user"]

    data = request.json.get("image")

    if not data:
        return jsonify({
            "error": "No image received"
        }), 400

    try:

        img_data = base64.b64decode(data.split(",")[1])

        npimg = np.frombuffer(img_data, np.uint8)

        img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

        if img is None:
            raise ValueError("file is not a valid image")

    except Exception as e:

        return jsonify({
            "error": f"Image decode failed: {e}"
        }), 500

    # -----------------------------
    # PREPROCESS IMAGE    # -----------------------------
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    img = cv2.resize(img, (224, 224))

    img = img.astype("float32") / 255.0

    img = np.expand_dims(img, axis=0)

    # -----------------------------
    # MODEL PREDICTION
    # -----------------------------
    pred = model.predict(img, verbose=0)[0]

    index = int(np.argmax(pred))

    confidence = round(float(pred[index]) * 100, 2)

    prediction = classes.get(index, "unknown")

    if prediction == NOT_WASTE_LABEL or confidence < CONFIDENCE_THRESHOLD * 100:
        return jsonify(not_waste_response(confidence))

    clean_prediction = prediction.replace("_", " ").lower()

    tip = tips.get(prediction, "No tip available")

    severity = severity_map.get(prediction, "unknown")

    card_color = color_map.get(prediction, "#616161")

    # -----------------------------
    # SAVE USER HISTORY (waste only)
    # -----------------------------
    user_history = get_user_history(user)

    entry = {

        "id": str(uuid.uuid4()),

        "image": data,

        "confidence": confidence,

        "tip": tip
    }

    user_history.setdefault(prediction, [])

    user_history[prediction].insert(0, entry)

    user_history[prediction] = user_history[prediction][:10]

    save_history()

    # -----------------------------
    # RESPONSE
    # -----------------------------
    response = {

        "prediction": prediction,

        "clean_prediction": clean_prediction,

        "confidence": confidence,

        "tip": tip,

        "severity": severity,

        "card_color": card_color,

        "is_waste": True
    }

    if prediction == "hazardous":

        response["warning"] = "⚠️ Hazardous waste detected!"

    return jsonify(response)

# -----------------------------
# HISTORY PAGE
# -----------------------------
@app.route("/history")
def view_history():

    if "user" not in session:
        return redirect("/login")

    user = session["user"]

    user_history = history.get(user, {})

    return render_template(
        "history.html",
        history=user_history
    )

# -----------------------------
# CLEAR HISTORY
# -----------------------------
@app.route("/clear_history", methods=["POST"])
def clear_history():

    if "user" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    user = session["user"]

    history[user] = {

        "biodegradable": [],

        "recyclable": [],

        "non_recyclable": [],

        "hazardous": []
    }

    save_history()

    return jsonify({
        "message": "History cleared!"
    })

# -----------------------------
# RUN APP
# -----------------------------
if __name__ == "__main__":

    app.run(debug=True)
    