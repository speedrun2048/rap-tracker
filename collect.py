
#!/usr/bin/env python3
import json
import os
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ITEM_ID = "19027209"
API_URL = "https://api.rolimons.com/items/v2/itemdetails"
DATA_FILE = Path("data/history.json")
TZ = ZoneInfo("Europe/Paris")


def main():
    now = datetime.now(TZ)

    if (
        os.getenv("GITHUB_EVENT_NAME") == "schedule"
        and now.hour != 20
    ):
        print("Not the 20:00 Paris run. Skipping.")
        return

    request = urllib.request.Request(
        API_URL,
        headers={
            "User-Agent": "Mozilla/5.0 RAPTracker/1.0",
            "Referer": "https://www.rolimons.com/",
        },
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)

    if not payload.get("success"):
        raise RuntimeError("Rolimon's API returned an error.")

    item = payload.get("items", {}).get(ITEM_ID)

    if item is None:
        raise RuntimeError("Item not found in Rolimon's API.")

    name = item[0]
    rap = item[2]

    if not isinstance(rap, (int, float)) or rap < 0:
        raise RuntimeError(f"Invalid RAP: {rap}")

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    if DATA_FILE.exists():
        history = json.loads(
            DATA_FILE.read_text(encoding="utf-8")
        )
    else:
        history = {
            "item_id": ITEM_ID,
            "item_name": name,
            "records": [],
        }

    today = now.date().isoformat()
    records = history.get("records", [])

    records = [
        record for record in records
        if record.get("date") != today
    ]

    records.append({
        "date": today,
        "rap": int(rap),
    })

    records.sort(key=lambda record: record["date"])

    history.update({
        "item_id": ITEM_ID,
        "item_name": name,
        "records": records,
        "updated_at": now.strftime("%Y-%m-%d %H:%M %Z"),
    })

    DATA_FILE.write_text(
        json.dumps(history, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Saved {name}: RAP {rap} on {today}")


if __name__ == "__main__":
    main()

    DATA_FILE.write_text(json.dumps(history, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {name}: RAP {rap} on {today}")

if __name__ == "__main__":
    main()
