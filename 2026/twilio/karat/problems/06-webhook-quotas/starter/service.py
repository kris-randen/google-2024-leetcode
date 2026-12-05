from models import window_start


def run(request):
    seen = []
    allowed = []
    for row in request["requests"]:
        now = row["at"]
        seen = [previous for previous in seen if previous >= window_start(now, request["window"])]
        fits = len(seen) < request["tenantLimit"]
        allowed.append(fits)
        if fits:
            seen.append(now)
    return {"decisions": allowed}
