# Which average describes an individual attempt?

Two teams get 1 of 2 and 2 of 2 correct. The average of 50% and 100% is 75%. Pooling three successes over four attempts agrees because the groups are equal.

Now the second team gets 8 of 8. Its percentage stays fixed. Does the pooled rate stay fixed? Count one vote per attempt. There are 1 + 8 successes and 2 + 8 attempts. That gives 90%. The shortcut still gives 75%, which answers a different question about an equally weighted choice of team.

**Try another setting.** A pump delivers 3 litres per minute for one minute and 1 litre per minute for three minutes. What single rate delivers the same amount over that time?

**Hint if you got 2.** Draw a box for each minute. Which rate fills three boxes?

**Check.** Six litres in four minutes means 1.5 litres per minute. Multiplying that rate by four recovers six litres. Run `python3 demo.py` to check the [fractions](demo.py). If you can explain which unit deserves one vote when the context changes, you have evidence of transfer.
