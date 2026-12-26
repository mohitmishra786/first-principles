def dispatch(events, handlers):
    topic, payload = events.popleft()
    handlers[topic](payload)
