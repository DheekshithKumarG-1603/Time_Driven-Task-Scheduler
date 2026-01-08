from flask import Flask, render_template, request, jsonify
import os

from scheduler.extractor import read_excel, read_pdf
from scheduler.validator import validate_input
from scheduler.scheduler import create_schedule

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    if not file:
        return jsonify({"error": "No file uploaded"}), 400

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    if file.filename.endswith(".xlsx"):
        df = read_excel(file_path)
    elif file.filename.endswith(".pdf"):
        df = read_pdf(file_path)
    else:
        return jsonify({"error": "Unsupported file format"}), 400

    validate_input(df)
    schedule = create_schedule(df)
    return jsonify(schedule)

if __name__ == "__main__":
    app.run(debug=True)
