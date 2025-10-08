from flask import Flask, redirect, url_for, render_template, request, send_from_directory
import os, subprocess, sys, tempfile, uuid, shutil


app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
RESULTS_FOLDER = "results"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULTS_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/run_script", methods=["POST"])
def run_script():
    data_file = request.files["data_file"]
    script_file = request.files["script_file"]

    if not data_file or not script_file:
        return "Missing files!"
    
    run_id = str(uuid.uuid4())
    run_dir = os.path.join(RESULTS_FOLDER, run_id)
    os.makedirs(run_dir)

    data_path = os.path.join(UPLOAD_FOLDER, data_file.filename)
    script_path = os.path.join(UPLOAD_FOLDER, script_file.filename)
    data_file.save(data_path)
    script_file.save(script_path)
    print(f"Running script {script_path} with data {data_path} in {run_dir}")

    try:
        result = subprocess.run(
            [sys.executable, script_path, data_path],   # python script.py data.csv
            capture_output=True,
            text=True,
            timeout=30
        )
        output = result.stdout or result.stderr
    except Exception as e:
        output = f"Error running script: {e}"
    
    print("finished running script")
    images = [f for f in os.listdir("/") if f.lower().endswith((".png", ".jpg", ".jpeg"))]
    print("found images:", images)

    return render_template("index.html", output=output, images=images, run_id=run_id)


@app.route("/results/<run_id>/<filename>")
def serve_result(run_id, filename):
    print(f"Serving file {filename} from run {run_id}")
    return send_from_directory(os.path.join(RESULTS_FOLDER, run_id), filename)

if __name__ == "__main__":
    app.run(debug=True)