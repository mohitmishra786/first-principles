# Diagnose understanding with faded examples and delayed retrieval

Check whether the learner can distinguish total work from work per unit time. For a novice, draw one box per minute. For an experienced engineer, ask which denominator a dashboard query uses.

## Fade the scaffolding

A service handled 60 requests in one minute and 60 in three minutes. The dashboard averages 60 and 20 requests per minute to get 40. Ask what volume that predicts over four minutes. It predicts 160, contradicting the recorded 120. Dividing total requests by elapsed minutes gives 30.

Now remove the formula. Two nonoverlapping windows recorded 6 errors in 20 requests and 4 in 80. Invite the learner to reconstruct a single error rate and explain what a box represents. A correct denominator with faulty arithmetic calls for a calculation check. Treating each window as one vote calls for redrawing the boxes. Check with [the experiment](../examples/experiment.py) after predicting.

Later, without the worked example, ask whether adding two simultaneous server rates gives the whole fleet rate. This time the servers share a time interval and process disjoint requests. Add counts and divide by the shared time once. If the learner can justify why the earlier denominator no longer applies, record that specific evidence. Offer the check without insisting on a quiz.

## Evidence limits

[Roediger and Karpicke, Test-enhanced learning, 2006](https://europepmc.org/article/MED/16507066), experiments 1–2, reports a delayed recall benefit for studied passages. [Butler, Repeated testing, 2010](https://europepmc.org/article/MED/20804289), experiment 3, examined cross-domain inferential transfer. These abstract-level findings motivate retrieval probes. They cannot predict an individual's progress or prescribe a universal review interval.
