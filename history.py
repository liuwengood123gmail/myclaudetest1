import csv
import io
import json
from datetime import datetime

sort_history = []
MAX_HISTORY = 1000


def add_to_history(items, result, metadata=None):
    if metadata is None:
        metadata = {}
    if len(sort_history) >= MAX_HISTORY:
        sort_history.pop(0)
    entry = {
        "input": items,
        "output": result,
        "timestamp": str(datetime.now()),
        "metadata": metadata,
    }
    sort_history.append(entry)


def get_history():
    return list(sort_history)


def search_history(query):
    results = []
    for entry in sort_history:
        for item in entry["input"]:
            if query in item:
                results.append(entry)
                break
    return results


def clear_history():
    sort_history.clear()


def export_history(fmt="json"):
    if fmt == "csv":
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(["input", "output", "timestamp"])
        for e in sort_history:
            writer.writerow([json.dumps(e["input"]), json.dumps(e["output"]), e["timestamp"]])
        return buf.getvalue()
    return json.dumps(sort_history)
