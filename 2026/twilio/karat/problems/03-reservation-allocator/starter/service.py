from models import schedule_key


def run(request):
    end_times = []
    assignments = {}
    for job in sorted(request["jobs"], key=schedule_key):
        for index, end in enumerate(end_times):
            if end < job["start"]:
                break
        else:
            index = len(end_times)
            end_times.append(0)
        end_times[index] = job["end"]
        assignments[job["id"]] = f"general:{index + 1}"
    return {"assignments": assignments, "rejected": []}
