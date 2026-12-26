# Why is the row missing after acceptance?

Run `python3 demo.py` and follow order 42. These are synthetic in-memory events.

1. [demo.py](demo.py) calls [api.submit](api.py). It appends a pair containing topic and order ID, then returns 202. The queue holds the pair while the row set remains empty.
2. The caller explicitly runs [worker.dispatch](worker.py). It takes one pair and resolves the topic using the injected handlers.
3. In live mode the bound method is rows.add. In preview mode it is audit.append. The same input and acknowledgement now produce a different effect.

Probe before and after dispatch. Searching for a function named “save” would miss the injected method. If a handler fails after removal, this example loses the event. There is no durable store or retry. In a deployed system a correlated commit record would be stronger evidence than an HTTP response. See [HTTP 202 semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3).
