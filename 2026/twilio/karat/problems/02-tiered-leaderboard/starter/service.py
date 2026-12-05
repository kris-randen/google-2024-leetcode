from models import first_choice


def run(request):
    scores = {}
    for ballot in request["ballots"]:
        tier = scores.setdefault(ballot["tier"], {})
        candidate = first_choice(ballot)
        tier[candidate] = tier.get(candidate, 0) + 1
    return {"ranking": {tier: sorted(counts, key=counts.get, reverse=True)
                        for tier, counts in scores.items()}}
