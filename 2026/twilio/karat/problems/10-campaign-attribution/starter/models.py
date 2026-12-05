def eligible(campaign, event):
    return (
        campaign["segment"] == event["segment"]
        and campaign["start"] <= event["at"] <= campaign["end"]
    )
