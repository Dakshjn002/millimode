# Millimode: load, quotas, cost and failure

## The load math

Write it down for the feature. Defaults when you do not know better: 20% of
users active a day, peak 5× the average.

```
1,000,000 users × 20% active = 200,000 a day
200,000 × 30 requests each   = 6,000,000 requests a day
6,000,000 ÷ 86,400           ≈ 70 requests a second on average
× 5 at peak                  ≈ 350 requests a second
```

350 requests a second is a few ordinary app servers and one well-indexed
database. It is not a reason for microservices. The things that break first
are usually shared limits, slow queries and work done inside the request.

## Shared limits: check every one

Anything one key, one IP or one process serves for everyone breaks first.
For each: cost an action × actions a user a day × users, against the limit.

| Shared thing | Typical ceiling | Example math |
|---|---|---|
| A platform API key | A free tier of 1,000 calls a day (maps, search, weather...) | 1,000 calls a day shared by everyone. 200,000 daily users doing one lookup each need 200× that |
| An AI provider budget | Tokens a minute and money a month | 200,000 users × 10 calls × 2,000 tokens = 4 billion tokens a day; price it |
| An email sender | Plan's daily cap | 1M sign-ups = 1M verification emails |
| SMS / WhatsApp | Per-number and per-account limits, cost a message | Price it per country |
| One server IP fetching other sites | Gets rate-limited or blocked | Use the provider's API, a proxy pool, or caching |
| In-memory state (maps, caches, locks) | One process | Lost on restart, not shared between instances |
| Database connections | Often 25 to 100 for the whole server | Instances × pool size must fit |

When a limit does not fit: cache, batch, make the call cheaper, move it to
the user's own key, or charge for it. Then tell the person the real ceiling
in the stamp.

## Cost

Give a number a month at 1,000, 100,000 and 1,000,000 users for anything
that is paid per use (AI, SMS, email, maps, search APIs, egress). If a free
tier pays for heavy users, say who pays at a million.

## Work outside the request

- Anything over ~1 second (AI, imports, emails, exports, image processing)
  goes to a background job; the UI shows progress.
- Jobs are idempotent (safe to run twice) and record their claim so two
  workers never do the same job.
- Cron jobs that loop over "all users" must page through them and finish
  before the next run; at a million users a 100 ms task a user is 28 hours.

## Failure

- A timeout on every outbound call (5 to 30 s), never infinite.
- Retries with exponential backoff and jitter, only for safe or idempotent
  calls; a cap on attempts.
- Idempotency keys on payments, orders and messages so a retry never doubles.
- When a dependency is down, degrade: show cached data, queue the write,
  say "try again in a minute". Never a blank page.
- Health check endpoint; errors reported to a tracker with a request id.

## Caching

Only when the math or a measurement says so. Cache what is read often and
changes rarely; key it per user or organization when it holds their data;
give it an expiry; know how it is invalidated.

## Deploys and servers

- Stateless app servers so more can be added; sessions and files not on
  local disk.
- A deploy must not drop requests or break the old version's clients
  mid-rollout (both versions run together for a minute).
- Static files and images through a CDN.

**Never resize, add or remove servers, change the database plan, or change
the hosting bill without asking.** Show the math, say what size the numbers
point to and from when, and let the person decide.
