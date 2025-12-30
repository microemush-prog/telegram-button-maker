import json
from typing import List, Dict

def build_telegram_keyboard(buttons: List[Dict]) -> dict:
    rows = {}
    for btn in buttons:
        r = btn.get("row", 1)
        if r not in rows:
            rows[r] = []
        if btn["type"] == "url":
            b = {"text": btn["text"], "url": btn["value"]}
        elif btn["type"] == "callback":
            b = {"text": btn["text"], "callback_": btn["value"]}
        else:
            b = {"text": btn["text"], "switch_inline_query": btn["value"]}
        rows[r].append(b)
    keyboard = [rows[r] for r in sorted(rows.keys())]
    return {"inline_keyboard": keyboard}

def export_to_json(buttons: List[Dict]) -> str:
    return json.dumps(build_telegram_keyboard(buttons), indent=2)