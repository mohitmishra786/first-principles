# The payment that did not answer

A shop asks a payment service to charge 30. No answer arrives in time. Should it try again?

Two different things may have happened.

| What was lost | Charged so far | What the shop sees |
| --- | --- | --- |
| The request | 0 | Nothing |
| The reply | 30 | Nothing |

The shop sees the same thing in both cases. Trying again is right in the first and charges twice in the second. Giving up is wrong in the first. No choice of timeout separates them, because a longer wait still ends in silence.

**The repair** is to make a repeat safe. The shop creates one identifier for this purchase and sends it with every attempt. The service remembers the identifier with the charge. When a repeat arrives, it returns the first receipt.

**Where the repair can fail.**

* The shop creates a new identifier for each attempt. The service then sees two purchases.
* The service records the charge and stops before it records the identifier. The repeat charges again. Store both in one transaction.
* The service forgets identifiers after a day and a repeat arrives later. State the limit.
* The service uses the amount as the identifier. A customer who really buys twice pays once.

Run `python3 demo.py` to lose each message in turn.
