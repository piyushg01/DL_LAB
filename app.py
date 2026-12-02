
from flask import Flask, Response
from pathlib import Path
import json

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

@app.route("/")
def home():
    return "Deep Learning Lab API is Running Successfully!"

@app.route("/code/<int:num>")
def get_code(num):

    if num < 1 or num > 15:
        return "Invalid practical number", 404

    suffix = {1: "st", 2: "nd", 3: "rd"}.get(num, "th")

    filename = f"{num}{suffix}_que.ipynb"
    filepath = BASE_DIR / filename

    if not filepath.exists():
        return "Notebook not found", 404

    with open(filepath, "r", encoding="utf-8") as file:
        notebook = json.load(file)

    code = []

    for cell in notebook["cells"]:
        if cell["cell_type"] == "code":
            code.append("".join(cell["source"]))

    full_code = "\n\n".join(code)

    return Response(full_code, mimetype="text/plain")


if __name__ == "__main__":
    app.run(debug=True)
