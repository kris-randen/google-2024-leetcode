from models import identity


class DeliveryReport:
    def __init__(self):
        self.messages = {}
        self.counts = {}

    def record(self, event):
        self.messages[identity(event)] = event["status"]
        tenant = self.counts.setdefault(event["tenant"], {})
        status = event["status"]
        tenant[status] = tenant.get(status, 0) + 1


def run(request):
    report = DeliveryReport()
    for event in request["events"]:
        report.record(event)
    return {"messages": report.messages, "counts": report.counts}
