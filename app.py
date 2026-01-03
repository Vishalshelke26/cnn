import os
import numpy as np
import tensorflow as tf
from flask import Flask, render_template, request, jsonify
from tensorflow.keras.preprocessing import image

# -----------------------------
# Flask App Initialization
# -----------------------------
app = Flask(__name__)

# -----------------------------
# Path Configuration
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "model", "cnn_model.keras")
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if not exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# -----------------------------
# Load Trained CNN Model
# -----------------------------
model = tf.keras.models.load_model(MODEL_PATH)
print("Model loaded successfully")

# -----------------------------
# Image Configuration
# (CHANGE only if your model was trained differently)
# -----------------------------
IMG_SIZE = 64  # e.g. 224x224 or 150x150

# -----------------------------
# Routes
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"})

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No file selected"})

    # Save uploaded image
    file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(file_path)

    # -----------------------------
    # Image Preprocessing
    # -----------------------------
    img = image.load_img(file_path, target_size=(IMG_SIZE, IMG_SIZE))
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # -----------------------------
    # Prediction
    # -----------------------------
    prediction = model.predict(img_array)

    # For Binary Classification (sigmoid output)
    confidence = float(prediction[0][0])

    if confidence > 0.5:
        label = "Dog"
        confidence_score = confidence * 100
    else:
        label = "Cat"
        confidence_score = (1 - confidence) * 100

    # -----------------------------
    # Response
    # -----------------------------
    return jsonify({
        "prediction": label,
        "confidence": round(confidence_score, 2)
    })


# -----------------------------
# Run Flask App
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)

