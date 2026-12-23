# Millimode: safety when a million strangers can reach it

At a million users, some of them are attackers, spammers and bots. Assume
every input is hostile and every id in a request is someone else's.

## Permissions (the most common real breach)

- On every request, on the server: who is this user, and may they touch
  this row? Filter by owner in the query itself.
- Never trust an id, role, price or owner sent by the browser.
- Listing, exporting and bulk endpoints get the same check as single reads.
- Admin and internal endpoints behind their own auth, never "hidden URLs".

## Input

- Validate type, length and format at every boundary (API, form, webhook,
  file, queue message) with a schema library.
- Parameterized queries only; never build SQL from strings.
- Escape output for its context (HTML, attributes, URLs). Frameworks do
  this unless you bypass them (`dangerouslySetInnerHTML`, `v-html`, `|safe`).
- Server-side requests to user-given URLs (webhooks, previews, imports):
  block private, loopback and cloud-metadata addresses, after DNS and on
  every redirect.
- File uploads: size limit, type checked by content not name, stored
  outside the web root or in object storage, served from another domain,
  scanned if users share them.

## Abuse and cost

- Rate limits per user and per IP on login, sign-up, reset, search,
  anything that sends a message, and anything that costs money (AI calls,
  SMS, email, paid APIs).
- Per-account quotas so one account cannot spend the whole platform's budget.
- Free tiers attract bots: verification, bot checks and limits before launch.
- Anything users can post publicly: report button, moderation, spam limits.
- Webhooks: verify the signature; reject replays.

## AI features

- The person's example must not live in the prompt as the only example; it
  biases the model for every other user. Give the reasoning in general
  terms, or several unlike examples.
- User text in a prompt is untrusted (prompt injection). The model must not
  be able to run actions or reveal other users' data because a user asked it to.
- Cap tokens per request and per user per day; show the user when they hit it.
- Answer in the user's language; never assume English.

## Secrets

- From environment variables or a secret manager, never in code, never in
  the browser bundle, never in logs or error messages.
- Different keys for development and production.
- A leaked key is rotated, not just deleted from git history. Rotating is
  the person's call; say what to rotate and why.

## Privacy law (a million users means many countries)

- GDPR (EU/UK), DPDP Act (India), CCPA/CPRA (California), LGPD (Brazil):
  collect only what you need, say why, let people export and delete it.
- Personal data out of logs, analytics events and error trackers.
- Know where data is stored; some customers and countries require a region.
- Cookie consent where required before non-essential tracking.

## Dependencies and deploy

- Lockfile committed; dependency alerts on; no package added for a few lines.
- HTTPS everywhere; HSTS; secure headers (CSP where you can).
- Error pages show a reference id, never a stack trace.
- Audit log for sensitive actions: who, what, when, from where.
