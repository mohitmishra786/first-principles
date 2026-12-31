# Both withdrawals were allowed

An account holds 100. Two people each withdraw 80 at the same time. The rule is that the balance never goes below zero.

Each withdrawal checks the balance and then subtracts. Each is correct alone.

| Order | Ana | Ben | Balance |
| --- | --- | --- | --- |
| 1 | checks, 100 is enough | | 100 |
| 2 | | checks, 100 is enough | 100 |
| 3 | subtracts 80 | | 20 |
| 4 | | subtracts 80 | -60 |

Neither subtraction is lost. The problem is that Ben acts on an answer that is no longer true. Making the subtraction atomic does not help, because the check still happens earlier.

**The repair** joins the check and the subtraction, so nobody runs between them. A lock around only the subtraction leaves the same hole. In a database, `UPDATE ... SET balance = balance - 80 WHERE balance >= 80` puts both into one statement. Then look at how many rows changed.

**Change one fact.** With 200 in the account, every order is safe. A test with plenty of money passes forever and shows nothing about the rule.

[The demo](demo.py) tries every order of these steps. That works because the model is tiny. In real code, a barrier placed after both checks forces the bad order.

Run `python3 demo.py`.
