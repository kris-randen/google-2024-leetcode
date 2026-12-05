def active_at(session, second):
    return session["start"] <= second <= session["end"]
