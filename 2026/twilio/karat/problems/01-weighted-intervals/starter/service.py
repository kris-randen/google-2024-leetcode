from models import active_at


def run(request):
    sessions = request["sessions"]
    result = {}
    for tenant in sorted({s["tenant"] for s in sessions}):
        own = [s for s in sessions if s["tenant"] == tenant]
        peak = max(
            sum(active_at(s, second) for s in own)
            for second in range(min(s["start"] for s in own),
                                max(s["end"] for s in own) + 1)
        )
        result[tenant] = {"peak": peak}
    return {"tenants": result}
