def submit(events, order_id):
    events.append(("order", order_id))
    return 202
