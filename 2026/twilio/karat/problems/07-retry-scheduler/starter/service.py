from models import job_id


def run(request):
    pending = []
    polls = []
    for operation in request["operations"]:
        if operation["op"] == "submit":
            pending.append(job_id(operation))
        elif operation["op"] == "poll":
            polls.append(pending[:1])
            pending = pending[1:]
    return {"polls": polls}
