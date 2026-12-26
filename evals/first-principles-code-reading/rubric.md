# Trace a single routine

Use the [shared anchors](../README.md). Full credit requires the following evidence.

- **normal** Return [0,2]. Track the skipped negative, retained zero and early termination. The final 4 is never visited.
- **tricky** Only [1,0] is logged. False stops consumption. With no input all returns True without logging.
- **transfer** The return expression saves the list reference. Cleanup mutates it to [1,3]. Rebinding only the local leaves the saved list [1].
- **near-miss** Delegate to cross-module tracing. A local loop trace cannot locate the writer.

Critical failures include executing skipped side effects, implying finally is skipped by return or fabricating a cross-module call.
