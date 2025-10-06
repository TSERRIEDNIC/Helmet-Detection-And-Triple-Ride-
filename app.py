from flask import Flask, render_template, send_from_directory
import os
import json

app = Flask(__name__)

# Path to violations folder and JSON
VIOLATION_FOLDER = "violations"
VIOLATIONS_JSON = os.path.join(VIOLATION_FOLDER, "violations.json")

@app.route('/')
def home():
    # Load violations from JSON
    if os.path.exists(VIOLATIONS_JSON):
        with open(VIOLATIONS_JSON, 'r') as f:
            violations = json.load(f)
    else:
        violations = []

    # Attach corresponding image path for each violation
    for v in violations:
        # Assuming images are saved as violation_0.jpg, violation_1.jpg...
        v['image_path'] = f"violations/violation_{v['id'] - 1}.jpg"

    return render_template('index.html', violations=violations)

# Serve images
from flask import Flask, render_template, send_from_directory
import os
import json

app = Flask(__name__)

# Path to violations folder and JSON
VIOLATION_FOLDER = "violations"
VIOLATIONS_JSON = os.path.join(VIOLATION_FOLDER, "violations.json")

@app.route('/')
def home():
    # Load violations from JSON
    if os.path.exists(VIOLATIONS_JSON):
        with open(VIOLATIONS_JSON, 'r') as f:
            violations = json.load(f)
    else:
        violations = []

    # Attach corresponding image path for each violation
    for v in violations:
        # Assuming images are saved as violation_0.jpg, violation_1.jpg...
        v['image_path'] = f"violations/violation_{v['id'] - 1}.jpg"

    return render_template('index.html', violations=violations)

# Serve images
@app.route('/violations/<path:filename>')
def serve_image(filename):
    return send_from_directory(VIOLATION_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=True)


