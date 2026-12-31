# Copies, identity and change

## Is this a copy or another fact?

Ask whether the two values should change together. If yes, they are one fact with two homes. If a later change must leave the older value alone, they are two facts, such as the current address and the address a parcel was sent to. The [experiment](../examples/experiment.py) has one of each. Whether a receipt should show the old product name is a business or legal question, so ask before choosing.

Keep a deliberate copy only when a measured read cost justifies it. Record the source, how late the copy may be, how to rebuild it and a check that compares them. Updating both in one transaction helps only if both live in the same store.

## Identity

Use an identifier that never needs to change. Email addresses, names and phone numbers change and get reused. Keep an internal identifier and put a uniqueness rule on the natural one when the business requires it. Decide early whether two records can turn out to describe the same person, because merging later touches every reference.

## Missing values

| Meaning | Reader's action |
| --- | --- |
| Not asked yet | Ask |
| Asked, declined to say | Do not ask again |
| Does not apply | Hide the field |

One empty field cannot tell these apart. In SQL, comparing with a null gives unknown, and a check constraint passes unless it is false. PostgreSQL's [constraint documentation](https://www.postgresql.org/docs/current/ddl-constraints.html) says that a check is satisfied when the expression is true or null. SQLite documents its rules under [CREATE TABLE](https://www.sqlite.org/lang_createtable.html). Test the missing case in your own store.

## Deleting

Removing a row can orphan others, erase history that a law requires or leave personal data in copies and backups. A deleted flag keeps the row, and every query must then remember to exclude it. List who still needs the fact and for how long.

## Rules the store cannot see

A rule across rows, such as “at most two active loans”, can fail when two writers check at once. Use a uniqueness rule, a lock or an isolation level that forbids it. The concurrency lesson covers this.

Codd's [relational model paper](https://doi.org/10.1145/362384.362685) argues that programs should not depend on how data is stored internally. That is a reason to model facts first and access paths second.
