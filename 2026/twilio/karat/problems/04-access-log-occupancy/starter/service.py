from models import occupant_key


def run(request):
    opened = {}
    intervals = []
    for event in request["events"]:
        person = occupant_key(event)
        if event["action"] == "enter":
            opened[person] = event["at"]
        elif person in opened:
            intervals.append([event["room"], person, opened.pop(person), event["at"]])
    return {"intervals": sorted(intervals), "anomalies": []}
