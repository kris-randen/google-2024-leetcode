from models import matches


def run(request):
    return {"allowed": [any(matches(rule, query) for rule in request["rules"])
                        for query in request["queries"]]}
