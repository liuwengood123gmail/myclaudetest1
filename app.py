from flask import Flask, render_template, request, jsonify
from quicksort import quicksort

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/sort", methods=["POST"])
def sort():
    data = request.get_json()
    items = data.get("items", [])
    if not all(isinstance(s, str) for s in items):
        return jsonify({"error": "All values must be strings"}), 400
    result = quicksort(items)
    return jsonify({"sorted": result})


if __name__ == "__main__":
    app.run(debug=True)
