from flask import Flask, render_template, request, jsonify
from quicksort import quicksort
from history import add_to_history, get_history, search_history, clear_history, export_history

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
    add_to_history(items, result)
    return jsonify({"sorted": result})


@app.route("/history", methods=["GET"])
def history():
    return jsonify(get_history())


@app.route("/history/search", methods=["GET"])
def history_search():
    query = request.args.get("q")
    results = search_history(query)
    return jsonify(results)


@app.route("/history/clear", methods=["GET"])
def history_clear():
    clear_history()
    return jsonify({"status": "cleared"})


@app.route("/history/export", methods=["GET"])
def history_export():
    format = request.args.get("format", "json")
    data = export_history(format)
    return data


if __name__ == "__main__":
    app.run(debug=True)
