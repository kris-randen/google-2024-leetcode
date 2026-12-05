from models import amount_due


def run(request):
    totals = {}
    for row in request["usage"]:
        totals[row["tenant"]] = row["units"]
    return {"invoices": {tenant: {"units": units, "cents": amount_due(units, request["rates"])}
                         for tenant, units in totals.items()}}
