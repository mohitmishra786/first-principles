# Logged in is not allowed

A shop lets customers open an invoice by number. Ana owns invoice 1 and Ben owns invoice 2. The page requires a login.

**Follow the request.** Ana signs in and asks for invoice 2. The first version checks that somebody is signed in, then loads the invoice. It never asks whether this person may see this invoice. Hiding other numbers from Ana's screen changes nothing, because she can type the number.

The fixed version makes ownership part of the lookup. A missing invoice and a forbidden one give the same answer, so the reply does not reveal which numbers exist.

**A second path, same shape.** Customers can search by name. The first version builds the query by joining text. A customer called O'Brien breaks it, which is the first sign that data is being read as instructions. A search text that contains a condition then returns everyone's records. The fix passes the text separately, so the database never reads it as a command. Removing quotes from the text would block one spelling and damage real names.

**Assume the fix fails.** The page's database account can read every table. Give it only the tables this page needs, and one mistake reveals less.

**What stays open.** Someone who steals Ana's session is treated as Ana. This change does not address that.

Run `python3 demo.py`. It uses invented records in memory.
