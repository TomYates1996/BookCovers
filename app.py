from flask import Flask, render_template, request, send_file
from pathlib import Path
import uuid
from render import render_cover
import webbrowser

app = Flask(__name__)

Path("uploads").mkdir(exist_ok=True)
Path("output").mkdir(exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        uid = str(uuid.uuid4())

        img_path = Path("uploads") / f"{uid}.jpg"
        request.files["image"].save(img_path)

        OUTPUT_DIR = Path.home() / "Pictures" / "BookCovers"
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        output = OUTPUT_DIR / f"{uid}.png"

        render_cover(
            genre=request.form["genre"],
            title=request.form["title"],
            author=request.form["author"],
            image=img_path,
            output=output
        )

        return send_file(output)

    return render_template("index.html")

if __name__ == "__main__":
    import threading
    threading.Timer(0.5, lambda: webbrowser.open("http://127.0.0.1:5000")).start()
    app.run(debug=False)