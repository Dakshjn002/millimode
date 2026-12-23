# Millimode: database at a million users

## Size it before you create it

For every new table, write one line: rows a year × bytes a row = size, then
add roughly the same again for indexes.

| Table | Rows | Size (data + indexes) | Verdict |
|---|---|---|---|
| users (1 KB a row) | 1,000,000 | ~2 GB | Fine on any database |
| orders, 5 a user a year (500 B) | 5,000,000 a year | ~5 GB a year | Fine; index user_id and created_at |
| events, 50 a user a day (200 B) | 18 billion a year | ~7 TB a year | ⚠️ Warn: retention, rollups or an analytics store |
| chat messages, 20 a user a day (500 B) | 7.3 billion a year | ~7 TB a year | ⚠️ Warn: partition by month, archive old |
| files stored in the database | any | huge | ❌ Store files in object storage, keep the key |

Show the warning in the stamp when a table grows past about 100 GB a year,
or past what the person's current plan holds:

```
⚠️ Database: `events` grows ~7 TB a year at 1M users (50 a day × 200 B).
   Your plan holds <X>. Fix: keep 90 days raw + daily rollups (~80 GB),
   when you pass ~50k daily users. Your call: retention period.
```

Never change the database plan or disk size yourself. Warn and ask.

## Every table

- **Owner column.** Every row belongs to a user or an organization, and
  every query filters by it. Fetching another owner's row by id answers
  "not found", never the row.
- **Primary key.** UUID (v7 if available) or bigint identity. Never an id a
  user can guess and walk through, if ids appear in URLs.
- **Index every filter, sort and foreign key.** A query with
  `WHERE owner_id = ? ORDER BY created_at DESC` needs an index on
  `(owner_id, created_at)`. Without it the query reads the whole table.
- **created_at / updated_at** in UTC (`timestamptz`). Show local time in the UI.
- **Uniques are per owner** where they should be (a team name is unique
  inside one organization, not worldwide).
- **Case-insensitive uniques** for things people type: email, username,
  domain. Store the lower-cased value or use a case-insensitive type.
- **Money** in integer minor units plus a currency code. Never floats.
- **Text.** UTF-8 everywhere. Names can hold any script, emoji and
  apostrophes; set limits by bytes and length, not by "letters only".
- **Soft delete** only when there is a reason (undo, audit). Otherwise
  delete, and make sure "delete my account" removes personal data.
- **NOT NULL and CHECK constraints** for rules that must always hold. The
  database enforces them for every code path; app code does not.

## Queries

- **Paginate everything a user can grow.** Keyset ("after this id") beats
  OFFSET past a few thousand rows. Never return an unbounded list.
- **No N+1.** One query for the list, one for the related rows, not one per row.
- **Select the columns you need.** Not `SELECT *` on wide tables.
- **Counts on big tables are slow.** Show "10,000+" or keep a counter.
- **Search.** `LIKE '%x%'` reads the whole table. Use full-text or trigram
  indexes, or a search service past a few million rows.
- **Bulk writes** in batches (500 to 5,000 rows), not one statement per row,
  not one giant transaction.
- **Transactions short.** Never call an outside API inside a database transaction.

## Connections

A database allows a fixed number of connections (often 100, sometimes 25 on
small managed plans) shared by every server instance. Instances × pool size
must stay under it, with room for migrations and a rolling deploy. Use a
pooler (PgBouncer or the provider's) before raising limits. "Too many
connections" is a capacity problem, not a code bug.

## Migrations on big tables

- Add a column as nullable or with a constant default; backfill in batches.
- Create indexes concurrently (`CREATE INDEX CONCURRENTLY` in Postgres).
- Never rename or drop a column the running code still reads: add new,
  deploy, move data, deploy, drop old.
- Guard with `IF NOT EXISTS` so a re-run is safe.
- Running a migration on production is the person's call. Write it, test it
  on a copy, then ask.

## Backups and growth

- Point-in-time recovery on, and a restore actually tested once.
- Know the retention for logs, events and soft-deleted rows; write it down.
- Old data that is rarely read goes to cheaper storage on a schedule.
