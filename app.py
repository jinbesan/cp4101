from flask import Flask, redirect, url_for, render_template, request, send_from_directory
import os, subprocess, sys, tempfile, uuid, shutil, time


app = Flask(__name__)
RESULTS_FOLDER = "results"
DATASETS_FOLDER = "datasets"
SCRIPTS_FOLDER = "scripts"
os.makedirs(RESULTS_FOLDER, exist_ok=True)
os.makedirs(DATASETS_FOLDER, exist_ok=True)
os.makedirs(SCRIPTS_FOLDER, exist_ok=True)


def load_datasets():
    datasets = os.listdir(DATASETS_FOLDER)
    if datasets:
        return datasets
    return []

def load_scripts():
    scripts = os.listdir(SCRIPTS_FOLDER)
    if scripts:
        return scripts
    return []

def run(data_filename, script_filename):


    run_id = str(uuid.uuid4())
    run_dir = os.path.join(RESULTS_FOLDER, run_id)
    os.makedirs(run_dir)

    data_filepath = os.path.join(DATASETS_FOLDER, data_filename)
    script_filepath = os.path.join(SCRIPTS_FOLDER, script_filename)
    new_datafilepath = os.path.join(run_dir, data_filename)
    new_scriptfilepath = os.path.join(run_dir, script_filename)

    shutil.copy(data_filepath, new_datafilepath)
    shutil.copy(script_filepath, new_scriptfilepath)

    try:
        result = subprocess.run(
            [sys.executable, script_filename, data_filename],   # python script.py data.csv
            capture_output=True,
            text=True,
            timeout=30,
            cwd=run_dir
        )
        output = result.stdout or result.stderr
    except Exception as e:
        output = f"Error running script: {e}"
    print(output)
    print("finished running script")
    images = [f for f in os.listdir(run_dir) if f.lower().endswith((".png", ".jpg", ".jpeg"))]
    print("found images:", images)
    return output, images, run_id


@app.route("/")
def home():
    datasets = load_datasets()
    scripts = load_scripts()

    

    return render_template("index.html", 
                           datasets=datasets, 
                           scripts=scripts
                           )

@app.route("/run_script", methods=["POST"])
def run_script():
    data_file = request.files["data_file"]
    script_file = request.files["script_file"]

    if not data_file or not script_file:
        return "Missing files!"
    
    data_file.save(os.path.join(DATASETS_FOLDER, data_file.filename))
    script_file.save(os.path.join(SCRIPTS_FOLDER, script_file.filename))


    output, images, run_id = run(data_file.filename, script_file.filename)

    return render_template("index.html", output=output, images=images, run_id=run_id)

# downloads file
@app.route("/results/<run_id>/<filename>")
def serve_result(run_id, filename):
    print(f"Serving file {filename} from run {run_id}")
    return send_from_directory(os.path.join(RESULTS_FOLDER, run_id), filename)

@app.route("/run_predefined", methods=["POST"])
def run_predefined():
    data_filename = request.form.get("dataset")
    script_filename = request.form.get("script")

    output, images, run_id = run(data_filename, script_filename)
    
    return render_template("index.html", output=output, images=images, run_id=run_id)

if __name__ == "__main__":
    app.run(debug=True)


def cleanup_old_runs():
    now = os.path.getmtime
    for folder in os.listdir(RESULTS_FOLDER):
        folder_path = os.path.join(RESULTS_FOLDER, folder)
        if os.path.isdir(folder_path):
            if now(folder_path) < (time.time() - 3600):  # older than 1 hour
                shutil.rmtree(folder_path)

