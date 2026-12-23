# Millimode: who a million users are

The person describing a feature pictures one user: themselves, on a fast
laptop, in their language, with a tidy test account. This file is the
picture to use instead. The numbers are planning defaults from public
research and common product patterns; replace them with the product's own
analytics as soon as it has any.

## The rule of big numbers

| Share of 1,000,000 | People | What it means |
|---|---|---|
| 1 in a million | 1 | Happens to someone every day once there are millions of actions |
| 0.1% | 1,000 | A "rare" edge case is a support queue |
| 1% | 10,000 | A bug for 1% is a bad review every hour |
| 10% | 100,000 | A whole country or language |
| 20% | 200,000 | Typical daily users |

Never dismiss a case as "rare" without multiplying it by a million.

## Six groups to design for

| Group | Rough share | What they need |
|---|---|---|
| **Brand-new users** | thousands every day | An empty screen that says what to do first; value in the first minute; no setup wall |
| **Everyday users** | most of the 20% who come daily | The core task in a few taps, fast, the same place every time |
| **Heavy users** (top 1%) | ~10,000 accounts, most of the data | Search, filters, bulk actions, keyboard shortcuts, pages that stay fast at 100,000 rows |
| **Phone on a slow network** | most traffic in much of the world | Light pages, big tap targets, works on 3G, does not lose input when the signal drops |
| **People with disabilities** | about 1 in 6 (WHO) | Screen reader, keyboard, zoom, contrast, captions, no colour-only meaning |
| **Bots and attackers** | always present | Rate limits, permission checks, validation; nothing they can enumerate or flood |

Plus: other languages and right-to-left scripts, other currencies and time
zones, older people, first-time internet users, shared family devices, and
people on a free plan who will never pay but still deserve it to work.

## How people actually use an app

Planning defaults:

- **They come back about 1 day in 5**, for a few minutes, while doing
  something else. Design for interruption: save as they go, resume where
  they left off.
- **They do not read.** They scan for the one button they need. Labels are
  verbs ("Send invoice"), not nouns ("Invoice management").
- **They decide fast.** If the first screen does not make sense in seconds,
  many leave and do not come back.
- **They wait badly.** Under 0.1 s feels instant, 1 s keeps their flow, over
  10 s loses them. Over 1 s: show progress. Over 10 s: run it in the
  background and notify them.
- **They make mistakes.** Typos, double taps, back button, wrong file.
  Accept loose input (spaces in phone numbers, any case in email), prevent
  doubles, offer undo.
- **They come from everywhere:** a link in an email, a shared URL, a
  notification. Every page must work when opened directly.

## What a million people agree they like

1. **Speed.** Fast pages beat clever features.
2. **One obvious next step** on every screen. One primary button.
3. **Their own language, currency, date format and time zone**, without asking.
4. **Forgiveness.** Undo, autosave, nothing typed is ever lost.
5. **Plain words.** No jargon, no internal names, no error codes alone.
6. **Trust.** Clear prices, no surprise charges, easy cancel, easy delete,
   privacy explained in a sentence.
7. **Respect for their time and attention.** Few notifications, each one
   useful, and an easy way to turn them off.

## What they hate (each one costs users at scale)

- Forced sign-up before seeing any value
- Forms that reject their real name, phone, address or email
- Losing what they typed after an error
- Spinners with no end, blank pages, raw error codes
- Pop-ups, dark patterns, hidden cancel buttons
- Being emailed at 3 a.m. their time
- An app that only works in English, on a laptop, with a mouse

## Turning this into a design

For any feature, answer in one line each:

1. What is the one task, and can a new user finish it in under a minute?
2. What does a brand-new account see? What does a 100,000-row account see?
3. What happens on a phone on 3G, in Arabic, with a screen reader?
4. What happens when the network drops mid-action, or the user taps twice?
5. What would a bot do with this, a thousand times a second?
6. What does it cost and how much does it store at 1,000, 100,000 and 1,000,000 users?
