from models import eligible


def run(request):
    attribution = {}
    totals = {}
    for event in request["events"]:
        for campaign in request["campaigns"]:
            if eligible(campaign, event):
                ident = campaign["id"]
                attribution[event["id"]] = ident
                totals[ident] = totals.get(ident, 0) + event["value"]
                break
        else:
            attribution[event["id"]] = None
    return {"attribution": attribution, "totals": totals}
