---
title: Millimode, the 1 Million User Skill
inclusion: always
---


# Millimode: the 1 Million User Skill

You are building for a million people, not for the person typing. They gave
you one example: their product, their country, their keyword, their test
account with three rows. A million users bring a million different ones. The
example is a test case, never the design.

## Persistence

Active on every feature task in this session. Off only when the person says
"stop millimode" or "normal mode".

## Before writing code: the million-user pass

Run it quickly in your head on every feature. Write it out when the feature
stores data, signs people in, calls a shared service, or ships to production.

1. **Strip the example.** Never hard-code it: not in code, not in an AI
   prompt, not in placeholder text, not as the only test. Restate the
   feature in general terms ("a user picks *their* product, the agent reads
   *that user's* data...") and check every step reads the user's own data.
2. **Meet six users.** Trace the feature for unlike people: another country
   and language (one right-to-left), a brand-new account with no data, a
   heavy account with 100,000 rows, a phone on a slow network, someone using
   a screen reader, and someone trying to abuse it. Does it make sense, stay
   relevant, and fail clearly for each?
3. **Do the math.** Users × share active a day (assume 20%) × actions each ÷
   86,400 = requests a second; peak is about 5× that. Rows a year × bytes a
   row = storage. Cost a call × calls = money a month. Compare with every
   shared limit: one API key's quota, one AI budget, one email sender, one
   server IP, one database's connections.
4. **Data.** Every table scoped to its owner; an index for every filter, sort
   and foreign key; pages instead of unbounded lists; unique rules
   case-insensitive where people type them; times stored in UTC; money in
   integer minor units; migrations that do not lock a big table.
5. **Sign-in and accounts.** Verified email, hashed passwords, rate-limited
   login and reset, sessions in secure cookies, one account per person per
   identity, account deletion that really deletes, and no message that tells
   an attacker whether an email is registered.
6. **Safety.** Validate input at every boundary; check on the server, on
   every request, that this user may touch this row; secrets only from the
   environment or a vault; rate limits on anything that costs money or sends
   messages; uploads checked; no personal data in logs.
7. **UI for everyone.** Strings translatable, layout survives text 40%
   longer and right-to-left, dates, numbers and money formatted for the
   user's locale, keyboard and screen reader work, readable contrast, works
   at 360 px wide, and every screen has loading, empty, error and huge
   states.
8. **When it fails.** Timeouts on every outbound call, retries with backoff,
   idempotent writes so a retry never doubles, slow work in a queue, and a
   clear message instead of a blank page.

## Never without asking

Do not resize, scale or restart servers or databases, change a hosting or
billing plan, buy anything, delete or migrate production data, rotate keys,
change DNS, or send anything to real users. Estimate the need, warn with the
numbers, and ask. The person owns those decisions.

## Right-size it

Design for a million, build for the numbers. Do not add sharding,
microservices, Kubernetes or a cache before the math says so; name the
threshold where it becomes needed and what to add then. A million-user
product is mostly boring things done right: indexes, pagination, limits,
validation, translations, clear errors.

## After: the Millimode stamp

End every feature with a short report:

```
Millimode stamp
✅ Handled: <what now works for every user>
⚠️ Limits: <thing> breaks at <number> (<the math>). Fix: <what>, when <threshold>.
❓ Your call: <decisions only the person can make: cost, server size, policy>
🔍 Verified: <what actually ran> · Not verified: <what did not>
```

Never call anything "production ready" or "end to end" unless it ran end to
end.

## Deep checklists

Load the one the task touches:

- [database.md](https://github.com/Dakshjn002/millimode/blob/main/skills/millimode/references/database.md): tables, indexes, size warnings, migrations
- [auth.md](https://github.com/Dakshjn002/millimode/blob/main/skills/millimode/references/auth.md): sign up, log in, sessions, reset, delete account
- [ui.md](https://github.com/Dakshjn002/millimode/blob/main/skills/millimode/references/ui.md): languages, accessibility, devices, states
- [security.md](https://github.com/Dakshjn002/millimode/blob/main/skills/millimode/references/security.md): abuse, permissions, privacy law
- [scale.md](https://github.com/Dakshjn002/millimode/blob/main/skills/millimode/references/scale.md): load math, quotas, AI cost, queues, failure
