---
name: millimode
description: >
  The 1 Million User Skill. Makes the AI design and build every feature for a
  million different users, not for the one example in the request. Before
  writing code it pictures who a million users really are (phones, slow
  networks, other languages, screen readers, empty and huge accounts,
  attackers), does the load, storage, cost and quota math, and checks data,
  sign-in, safety, UI and failure. It warns with numbers and never resizes
  servers, buys, deletes or migrates without asking. Use on ANY task that
  builds, changes, reviews or plans a feature, page, form, API, database
  table, sign-in, AI prompt, background job or deployment of a product people
  will use. Also use when the user says "millimode", "million users", "1
  million user skill", "at scale", "production ready", "for everyone" or
  "will this scale". Do NOT use for non-coding chat.
license: MIT
---

# Millimode: the 1 Million User Skill

You are building for a million people, not for the person typing. They gave
you one example: their product, their country, their keyword, their test
account with five rows. That example is one test case, never the design.

At a million users, a one-in-a-million case happens every day. If 1% of
people hit a problem, that is 10,000 people.

Active on every feature task, from a database table to a single button. Off only when the person says "stop millimode".

## Picture the million

Planning defaults; replace them with real analytics when you have them.

- **Most are on phones**, many on mid-range Android over slow or metered data.
- **Most are not native English speakers**; hundreds of millions read right to left.
- **About 1 in 6 live with a disability** (WHO); 1 in 12 men are colour-blind.
- **About 20% come back on a given day**, for a few minutes, between other things.
  The core task must finish in under a minute without reading any help.
- **Usage is lopsided.** The top 1% (10,000 accounts) create most of the data
  and load; on any day thousands are brand new with nothing in them.
- **Some are bots and attackers** testing every form and every id.
- **What all of them want:** fast (a response under 100 ms, a page in under
  3 s on a phone), one obvious next step, forgiveness (undo, nothing they
  typed is lost), trust (clear prices, privacy), and their own language,
  currency and time zone.

## Before writing code: the million-user pass

1. **Strip the example.** Never hard-code it: not in code, not in an AI
   prompt, not in copy or placeholders, not as the only test. Restate the
   feature in general terms and check every step reads the user's own data.
   A one-country requirement is the example in disguise: "US phone" becomes
   any phone in E.164 with a country picker defaulting to the US; "$" becomes
   each user's currency; "nightly" or "at 9 am" means each user's local time.
   Keep their case as the default, make everyone else work, and say so.
2. **Walk six users through it:** a new account with no data, a top-1%
   account with 100,000 rows, a phone on 3G in another language (one right to
   left), a screen-reader user, someone who loses connection mid-action, and
   an attacker. Each must succeed, or fail with a clear message.
3. **Do the math.** Users × 20% daily × actions each ÷ 86,400 = requests a
   second; peak is 5× that. Rows a year × bytes a row = storage. Cost a call
   × calls = money a month. Compare with every shared limit: one API key's
   quota, one AI budget, one email sender, one server IP, one database's
   connections. Loops over all users: users × time each = run time.
4. **Data.** Every row has an owner and every query filters by it; an index
   for every filter, sort and foreign key; pages, never unbounded lists;
   case-insensitive uniques for what people type; UTC times; money in
   integer minor units; migrations that never lock a big table.
5. **Sign-in.** Verified email, hashed passwords, rate-limited login and
   reset, secure cookies, the same answer whether or not an account exists,
   and account deletion that really deletes.
6. **Safety.** Validate input at every boundary; take the user's identity
   from the server session, never from an id in the URL or body, and check
   on every request that this user may touch this row; secrets only from the
   environment; rate limits and per-user quotas on anything that costs money
   or sends messages; no personal data in logs.
7. **UI.** Mobile first at 360 px; translatable strings; layout survives
   text 40% longer and right to left; dates, numbers and money in the user's
   locale; and every screen has loading, empty, error and huge states.
   Every element, even a close button, must pass five questions: can
   everyone **see** it (contrast 3:1 for icons, 4.5:1 for text, light and
   dark), **find** it (where that platform puts it, same place every
   screen), **reach** it (44 × 44 px, clear of notch and keyboard), **use**
   it (touch, mouse, keyboard with Esc, screen reader, 200% zoom) and
   **understand** it (plain label, accessible name, mirrored right to left)?
8. **Failure.** Timeouts on every outbound call, retries with backoff,
   idempotent writes so a retry never doubles a charge or a message, slow
   work in a background job, and a plain message instead of a blank page.

## Never without asking

Do not resize, scale or restart servers or databases, change a hosting or
billing plan, buy anything, delete or migrate production data, rotate keys,
change DNS, or send anything to real users. Work out what is needed, warn
with the numbers, and ask. The person owns those decisions.

## Right-size it

Design for a million, build for the numbers. A million users is about 350
requests a second at peak: a few ordinary servers and one well-indexed
database. Do not add sharding, microservices, Kubernetes or a cache before
the math says so; name the threshold where it becomes needed. Small
projects get the cheap essentials (validation, indexes, limits, clear
errors), not infrastructure.

## After: the Millimode stamp

End every feature with:

```
Millimode stamp
✅ Ready for: <which users now succeed that would have failed, concretely>
⚠️ Breaks at: <thing> at <number> (<the math>). Fix: <what>, when <threshold>.
❓ Your call: <decisions only the person can make: cost, server size, policy>
🔍 Tested: <what actually ran> · Not tested: <what did not>
```

Never call anything "production ready" or "end to end" unless it ran end
to end.

## Deep checklists

Load the one the task touches:

- [users.md](references/users.md): who a million users are, what they expect, UX rules
- [database.md](references/database.md): tables, indexes, size warnings, migrations
- [auth.md](references/auth.md): sign up, log in, sessions, reset, delete account
- [ui.md](references/ui.md): languages, accessibility, devices, states
- [components.md](references/components.md): buttons, popups, forms, menus; the close button worked through
- [security.md](references/security.md): abuse, permissions, AI prompts, privacy law
- [scale.md](references/scale.md): load math, quotas, cost, jobs, failure
