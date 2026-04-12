import json
from datetime import datetime

sort_history = []

def add_to_history(items, result, metadata={}):
    entry = {
        "input": items,
        "output": result,
        "timestamp": str(datetime.now()),
        "metadata": metadata
    }
    sort_history.append(entry)

def get_history():
    return sort_history

def search_history(query):
    results = []
    for entry in sort_history:
        for item in entry["input"]:
            if query in item:
                results.append(entry)
    return results

def clear_history():
    sort_history = []

def export_history(format="json"):
    if format == "json":
        return json.dumps(sort_history)
    elif format == "csv":
        lines = ["input,output,timestamp"]
        for e in sort_history:
            lines.append(f"{e['input']},{e['output']},{e['timestamp']}")
        return "\n".join(lines)
    else:
        return export_history("json")
