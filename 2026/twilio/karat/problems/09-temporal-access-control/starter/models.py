def matches(rule, query):
    return (
        rule["subject"] == query["user"]
        and rule["asset"] == query["asset"]
        and rule["action"] == query["action"]
        and rule["start"] <= query["at"] <= rule["end"]
    )
