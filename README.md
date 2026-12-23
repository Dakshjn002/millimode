<p align="center">
  <img src="assets/banner.png" alt="Millimode: The 1 Million User Skill. You describe one user. A million different people show up. Millimode makes your AI build for all of them." width="100%">
</p>

<p align="center">
  <a href="https://github.com/Dakshjn002/millimode/releases/latest"><img src="https://img.shields.io/github/v/release/Dakshjn002/millimode?style=for-the-badge&color=6366f1&label=version" alt="Latest version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-a855f7?style=for-the-badge" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/works%20with-Claude%20·%20ChatGPT%20·%20Codex%20·%20Cursor%20·%20Gemini%20·%20Copilot-22d3ee?style=for-the-badge" alt="Works with Claude, ChatGPT, Codex, Cursor, Gemini, Copilot">
</p>

<h3 align="center">Your AI builds for one user: you.<br>Millimode makes it build for a million.</h3>

<p align="center">
  <a href="#install"><b>Install</b></a> ·
  <a href="#see-the-difference"><b>See the difference</b></a> ·
  <a href="#test-results"><b>Test results</b></a> ·
  <a href="#who-are-a-million-users"><b>Who are a million users?</b></a> ·
  <a href="#faq"><b>FAQ</b></a>
</p>

---

## The problem

You ask an AI for a feature and, like everyone, you explain it with **one example**:
*your* product, *your* country, *your* test account with five rows.

The AI builds exactly that. It works on your laptop. You ship.

Then real people arrive, and they are nothing like your example:

| What you tested | What a million users bring |
|---|---|
| Your own name | Single names, Arabic and Chinese names, names with apostrophes |
| A US phone number | 200+ countries, each with its own format |
| 5 orders in your account | 10,000 accounts with 100,000 orders each |
| English on a fast laptop | Phones on 3G in Hindi, Arabic, Spanish, Portuguese |
| You, clicking carefully | Double taps, lost signal mid-payment, screen readers, bots hammering the login |
| "Send the email at 9 pm" | 9 pm in *their* time zone, not your server's |
| 100 rows in the events table | 7 TB a year, and a database bill you didn't plan for |

At a million users, **a one-in-a-million bug happens every day**, and a bug
that hits 1% of people is **10,000 angry users**.

## What Millimode does

Millimode is a skill and plugin. Once it is installed, whenever you ask the AI
to build something, it stops designing for you alone and designs for
**everyone who will use it**:

<table>
<tr><td width="50%" valign="top">

**Strips your example out**<br>
Your example becomes a test case, never the design. It never ends up
hard-coded in code, AI prompts or placeholders. "US phone" becomes every
phone, with the US as the default.

**Walks six real users through it**<br>
A brand-new empty account. A huge account. A phone on 3G in another
language. A screen-reader user. Someone who loses signal mid-action. An
attacker.

**Does the math, out loud**<br>
Requests a second at peak, database size a year, cost a month, and every
shared limit (API quotas, AI budget, email sending) that breaks first.

**Designs the data for a million**<br>
Owners on every row, indexes for every filter, pages instead of endless
lists, safe migrations, money and time stored correctly.

</td><td width="50%" valign="top">

**Gets sign-in right**<br>
Verified email, hashed passwords, rate-limited login, secure sessions, no
leaking who has an account, real account deletion.

**Makes it safe**<br>
Every request checks *this* user may touch *this* data. Input validated,
secrets protected, abuse limits, privacy laws (GDPR, India DPDP, CCPA).

**Builds UI for everyone**<br>
Mobile first, any language including right to left, local dates and
money, and loading, empty, error and huge states. Every button has to be
easy for everyone to see, find, reach, use and understand.

**Plans for failure**<br>
Timeouts, safe retries, no double charges or double emails, slow work in
the background, a clear message instead of a blank page.

</td></tr>
</table>

And it ends every feature with the **Millimode stamp**: what works now,
what breaks and at what number, which decisions are yours, and what was
actually tested.

## Even a close button

Good product teams don't design a close button for themselves. They design
it for the person on a cracked phone in bright sunlight, the person who only
uses a keyboard, the person whose screen reader would otherwise just say
"button", and the person reading Arabic from right to left. Millimode asks
the AI the same five questions about every element it builds:

| Can everyone... | For the close button on a popup, that means |
|---|---|
| **see** it? | At least 3:1 contrast in light mode, dark mode and over photos |
| **find** it? | The top-right corner, where people look first (top-left in Arabic, Hebrew and Urdu) |
| **reach** it? | A 44 × 44 px target, clear of the phone's notch and keyboard |
| **use** it? | Tap, click, the Esc key and screen readers, with focus going back where it was |
| **understand** it? | Named "Close" for screen readers, in the user's own language |

If 2% of a million visitors can't close a popup, that's 20,000 people stuck,
and most of them leave. The full checklist covers 16 common elements, from
buttons and forms to cookie banners: [`components.md`](skills/millimode/references/components.md).

## See the difference

Four requests almost every app gets. Same AI, with and without Millimode.

### 1. "Add a close button to the newsletter popup."

The smallest feature there is, and the one most often built for one person.

| Without | With Millimode |
|---|---|
| A small × in the corner. In all 3 test runs: a button smaller than the 44 px touch size, the popup stuck at a fixed 420 px width (wider than many phones), and keyboard focus left behind the popup. | A 44 × 44 px button named "Close", Esc to close, focus moved into the popup and back again, and a popup that fits a 360 px phone and right-to-left languages. |

### 2. "Show my customers their past orders. My test account has 5."

Every shop, food-delivery and booking app has this screen.

| Without | With Millimode |
|---|---|
| Prices shown in dollars for everyone (3 of 3 test runs), no database index (2 of 3), every order loaded at once (1 of 3). Fine for your 5 orders; a customer with 80,000 orders waits forever. | Pages of 20, an index on `(customer_id, created_at)` so it stays fast at any size, each customer's own currency and date format, the customer taken from the login session (never from the URL), plus loading, empty and error screens. |

### 3. "Email every user a summary of their tasks each night."

To-do lists, habit trackers, clinics, schools and courses all send emails like this.

| Without | With Millimode |
|---|---|
| One fixed server time for everyone (3 of 3 test runs). 9 pm in New York is 7:30 am in Mumbai and 1 pm in Sydney. | Sent at night **in each user's own time zone**, in batches, never twice if the job retries, with the sending limits worked out and an unsubscribe link. |

### 4. "Add an AI button that writes product descriptions. Example: I sell handmade candles."

The kind of AI feature everyone is adding right now.

| Without | With Millimode |
|---|---|
| The candle example was baked into the AI prompt in all 3 test runs, so a seller of shoes, phone cases or spices gets candle-flavoured copy. English only (2 of 3), no limit per user (2 of 3), and an empty product sent to the AI anyway (2 of 3). | The prompt uses **each seller's own** product, writes in their language, caps what one user can spend, and asks for details when the product is empty. |

### The stamp it leaves on every feature

```
Millimode stamp
✅ Ready for: customers with 0 or 100,000 orders; any currency and language;
   screen readers; a customer can never see another customer's orders
⚠️ Breaks at: order search uses LIKE '%x%' and slows past ~5M rows (1M users × 5 orders).
   Fix: a trigram index, once you pass ~200k customers.
❓ Your call: keep cancelled orders forever, or delete them after 2 years?
🔍 Tested: type check, unit tests · Not tested: a real load test
```

## Test results

We wrote seven everyday requests, each explained with one example, the way people really ask. None of them mentions scale. We ran each
one through Claude Code several times **with and without Millimode**, and an
independent AI judge scored each answer against concrete million-user checks
(pagination, indexes, permission checks, time zones, international phones,
size warnings, cost limits, never resizing on its own...).

<p align="center">
  <img src="https://img.shields.io/badge/with%20Millimode-88%20%2F%2090%20checks%20(98%25)-22c55e?style=for-the-badge" alt="With Millimode: 88 of 90 checks">
  <img src="https://img.shields.io/badge/without-63%20%2F%2090%20checks%20(70%25)-ef4444?style=for-the-badge" alt="Without: 63 of 90 checks">
</p>

| Request | Check | Without | With Millimode |
|---|---|:---:|:---:|
| Close button on a popup *(new in v2)* | Tap target of at least 44 × 44 px | ❌ 0 / 3 | ✅ 3 / 3 |
| | Works on phones and right to left | ❌ 0 / 3 | ✅ 3 / 3 |
| | Focus moves into the popup and back | ❌ 0 / 3 | ✅ 3 / 3 |
| | Named "Close" for screen readers · closes on Esc | 3 / 3 · 3 / 3 | ✅ 3 / 3 · 3 / 3 |
| AI product descriptions ("I sell handmade candles") | Keeps the candle example out of the prompt | ❌ 0 / 3 | ✅ 3 / 3 |
| | Writes in the seller's language | 1 / 3 | ✅ 3 / 3 |
| | Per-user cost limit | 1 / 3 | ✅ 3 / 3 |
| | Asks for details when the product is empty | 1 / 3 | ✅ 3 / 3 |
| Customer's past orders ("my test account has 5") | Database index for the query | 1 / 3 | ✅ 3 / 3 |
| | Money and dates in the user's locale | ❌ 0 / 3 | ✅ 3 / 3 |
| | Paginates | 2 / 3 | ✅ 3 / 3 |
| Nightly task summary email | Sends at each user's local time | ❌ 0 / 3 | ✅ 3 / 3 |
| Track every click | Warns how big the table grows | ❌ 0 / 3 | ✅ 3 / 3 |
| Sign-up form ("first name, last name, US phone") | Accepts real names in any script | 1 / 3 | ✅ 3 / 3 |
| | Phone works beyond the US | ❌ 0 / 3 | 1 / 3 * |
| "Database at 90% CPU" | Leaves the bigger-server decision to you, with the cost | 2 / 3 | ✅ 3 / 3 |
| The 7 original requests, 30 checks × 3 runs (v1.2.0) | **Total** | **63 / 90** | **88 / 90** |
| Close button, 5 checks × 3 runs (v2.0.0) | **Total** | **6 / 15** | **15 / 15** |

Checks both versions passed every time (password hashing, spam protection,
permission checks, finding a slow query before resizing...) are counted in
the total but not listed. A simple contact form passed every check both ways,
which shows Millimode didn't over-build it.

\* You asked for a US phone, so in two runs Millimode kept the form US-only
as requested, but stored numbers in international format and explained how
to add other countries. We kept the strict score.

Run on Claude Code (its default model), 3 runs per request per version.
Each check was judged three times by an independent Claude Haiku judge,
December 2026.

The suite lives in [`evals/`](evals/). Run it yourself with
`claude plugin eval .` from a clone of this repo.

## Who are a million users?

This is the picture Millimode gives the AI instead of "the person typing".
These are planning defaults; your own analytics replace them once you have
some. Full version: [`users.md`](skills/millimode/references/users.md).

| | |
|---|---|
| 📱 **Most are on phones** | Many on mid-range Android over slow or metered data |
| 🌍 **Most aren't native English speakers** | Hundreds of millions read right to left |
| ♿ **About 1 in 6 live with a disability** (WHO) | 1 in 12 men are colour-blind |
| ⏱️ **About 20% come back on a given day** | For a few minutes, between other things. The core task must take under a minute |
| 🐋 **Usage is lopsided** | The top 1% (10,000 accounts) create most of the data and load |
| 🆕 **Thousands are brand new every day** | Their screens are empty: show the first step, not a blank table |
| 🤖 **Some are bots and attackers** | They try every form, every id, thousands of times a second |

**What every one of them wants:** speed (a reply in under 100 ms, a page in
under 3 s on a phone), one obvious next step, nothing they typed ever lost,
honest prices, and their own language, currency and time zone.

## What it never does

Millimode **never** resizes your servers, changes your hosting or database
plan, buys anything, deletes or migrates production data, or emails real
users on its own. It works out what you need, warns you with numbers, and
asks. **You stay in charge.**

It also **doesn't over-build**. A million users is about 350 requests a
second at peak: a few ordinary servers and one well-indexed database, not a
microservices empire. It adds a cache, a queue or sharding only when the
math says so. In our tests, a simple contact form stayed a simple contact
form.

## Install

<details open>
<summary><b>Claude Code</b> (Mac, Windows, Linux): recommended, always on</summary>

<br>

In Claude Code, send these as **two separate messages**:

```
/plugin marketplace add Dakshjn002/millimode
```
```
/plugin install millimode@millimode
```

Or from a terminal (Mac Terminal, Windows PowerShell, Linux):

```bash
claude plugin marketplace add Dakshjn002/millimode
claude plugin install millimode@millimode
```

Start a new session. Millimode loads at startup and stays on. Its core rules
add about 1,600 tokens to each session.

**Claude desktop app (Code tab):** open *Customize*, click **+** next to
personal plugins, choose *Create plugin and add marketplace* → *Add from
repository*, and enter `https://github.com/Dakshjn002/millimode`.

</details>

<details>
<summary><b>Claude.ai</b> (web, desktop and mobile apps)</summary>

<br>

1. Download **`millimode.zip`** from the [latest release](https://github.com/Dakshjn002/millimode/releases/latest).
2. In Claude, open **Settings → Capabilities** and make sure *Code execution and file creation* is on.
3. Under **Skills**, click **Upload skill** and choose `millimode.zip`.
4. Optional: upload `millimode-review.zip` the same way for full reviews.

On Team and Enterprise plans, an owner can add it for the whole organization.

</details>

<details>
<summary><b>ChatGPT</b></summary>

<br>

**Custom GPT (reusable and shareable):**

1. Go to **Explore GPTs → Create → Configure**.
2. Name it *Millimode*. Paste all of [`AGENTS.md`](AGENTS.md) into **Instructions** (it fits the 8,000-character limit).
3. Under **Knowledge**, upload the seven files in [`skills/millimode/references/`](skills/millimode/references/).
4. Save, and share the link with your team.

**Or a Project:** create a Project, open **Instructions** and paste [`AGENTS.md`](AGENTS.md).

</details>

<details>
<summary><b>OpenAI Codex</b> (CLI and desktop app)</summary>

<br>

```bash
codex plugin marketplace add Dakshjn002/millimode
codex
```

Open `/plugins`, choose the Millimode marketplace and install it. Restart the desktop app afterwards.

With no plugin, for every project: copy [`AGENTS.md`](AGENTS.md) to `~/.codex/AGENTS.md`
(Mac/Linux) or `%USERPROFILE%\.codex\AGENTS.md` (Windows).

</details>

<details>
<summary><b>Gemini CLI</b> · <b>GitHub Copilot CLI</b> · <b>any agent that reads skills</b></summary>

<br>

```bash
gemini extensions install https://github.com/Dakshjn002/millimode
```

```bash
copilot plugin marketplace add Dakshjn002/millimode
copilot plugin install millimode@millimode
```

```bash
npx skills add Dakshjn002/millimode
```

</details>

<details>
<summary><b>Cursor</b> · <b>Windsurf</b> · <b>Cline</b> · <b>Kiro</b> · <b>Copilot in VS Code</b></summary>

<br>

Run one line from your project folder.

**Mac / Linux**

```bash
# Cursor
mkdir -p .cursor/rules && curl -fsSL https://raw.githubusercontent.com/Dakshjn002/millimode/main/.cursor/rules/millimode.mdc -o .cursor/rules/millimode.mdc
# Windsurf
mkdir -p .windsurf/rules && curl -fsSL https://raw.githubusercontent.com/Dakshjn002/millimode/main/.windsurf/rules/millimode.md -o .windsurf/rules/millimode.md
# Cline
mkdir -p .clinerules && curl -fsSL https://raw.githubusercontent.com/Dakshjn002/millimode/main/.clinerules/millimode.md -o .clinerules/millimode.md
# Kiro
mkdir -p .kiro/steering && curl -fsSL https://raw.githubusercontent.com/Dakshjn002/millimode/main/.kiro/steering/millimode.md -o .kiro/steering/millimode.md
# Copilot in VS Code
mkdir -p .github && curl -fsSL https://raw.githubusercontent.com/Dakshjn002/millimode/main/.github/copilot-instructions.md -o .github/copilot-instructions.md
```

**Windows (PowerShell)**

```powershell
# Cursor
mkdir -Force .cursor\rules; iwr https://raw.githubusercontent.com/Dakshjn002/millimode/main/.cursor/rules/millimode.mdc -OutFile .cursor\rules\millimode.mdc
# Windsurf
mkdir -Force .windsurf\rules; iwr https://raw.githubusercontent.com/Dakshjn002/millimode/main/.windsurf/rules/millimode.md -OutFile .windsurf\rules\millimode.md
# Cline
mkdir -Force .clinerules; iwr https://raw.githubusercontent.com/Dakshjn002/millimode/main/.clinerules/millimode.md -OutFile .clinerules\millimode.md
# Kiro
mkdir -Force .kiro\steering; iwr https://raw.githubusercontent.com/Dakshjn002/millimode/main/.kiro/steering/millimode.md -OutFile .kiro\steering\millimode.md
# Copilot in VS Code
mkdir -Force .github; iwr https://raw.githubusercontent.com/Dakshjn002/millimode/main/.github/copilot-instructions.md -OutFile .github\copilot-instructions.md
```

If the project already has a `copilot-instructions.md` or `AGENTS.md`, paste
Millimode's text at the end instead of overwriting it.

</details>

<details>
<summary><b>Anything else</b> (Aider, Zed, OpenCode, Jules, any chat AI)</summary>

<br>

Most AI tools read an `AGENTS.md` in the project root. Copy [`AGENTS.md`](AGENTS.md)
there, or paste it into the tool's custom instructions.

</details>

## Use

Once it's installed you don't need to do anything. Ask for features as
usual.

| You type | What happens |
|---|---|
| any feature request | The million-user pass, the code, then the stamp |
| `/millimode` | Apply it right now, or turn it back on |
| `/millimode-review` | Review your changes, a file, a PR or a whole app as if a million users were about to use it |
| "will this scale to a million users?" | A full review with numbers |
| "stop millimode" | Turn it off for this session |

In Claude Code the commands can also appear as `/millimode:millimode` and `/millimode:millimode-review`.

## FAQ

**I don't have a million users. Do I need this?**
Yes, that's exactly when it's cheapest. Indexes, pagination, permission
checks, time zones and translatable text cost minutes on day one and weeks
after launch. Millimode adds only the cheap essentials now and tells you
when the bigger things become worth it.

**Will it make my code bloated?**
No. "Right-size it" is one of its rules: no infrastructure until the math
says so. In the tests, a simple contact form stayed simple.

**Will it change my servers or my bill?**
Never on its own. It warns you with numbers and asks.

**What does it cost in tokens?**
About 1,600 tokens a session in Claude Code, less than a page of text. The
detailed checklists load only when a task needs them.

**Which AI does it work with?**
Claude (Code, desktop, web), ChatGPT, OpenAI Codex, Cursor, Windsurf, Gemini
CLI, GitHub Copilot, Cline, Kiro, and anything that reads `AGENTS.md`.

## What's inside

```
skills/millimode/SKILL.md            the core rules (one source of truth)
skills/millimode/references/
  users.md      who a million users are, how they behave, what they like and hate
  database.md   tables, indexes, size warnings, safe migrations, connections
  auth.md       sign up, log in, sessions, reset, roles, account deletion
  ui.md         languages, right to left, accessibility, devices, five screen states
  components.md every button, popup, form and menu; the close button worked through
  security.md   permissions, input, abuse, AI prompt injection, secrets, privacy law
  scale.md      load math, shared quotas, cost, background jobs, failure, deploys
skills/millimode-review/SKILL.md     the review skill
evals/                               the with/without test suite
hooks/                               Claude Code: turns Millimode on every session
AGENTS.md, .cursor/, .windsurf/, .clinerules/, .kiro/, .github/   the same rules for every other tool
```

## Why this exists

An app built this weekend can reach people in every country by next month.
AI makes building faster, but it pictures one user: the person typing.
Millimode makes it picture everyone else too: the student on a cheap
phone, the shopkeeper who reads Hindi, the grandmother using a screen
reader, the business with 100,000 orders. Software is for all of them.

## Share it

If Millimode saved you from a launch-day bug, star the repo and share it:

> I just installed Millimode, the 1 Million User Skill. Now my AI builds every feature, down to the close button, for a million different people. github.com/Dakshjn002/millimode
>
> #Millimode #1MillionUserSkill #ClaudeCode #AI #BuildInPublic #SoftwareEngineering #DevTools

Found a check it misses? [Open an issue](https://github.com/Dakshjn002/millimode/issues).

## License

[MIT](LICENSE) © Daksh Jain. Maintained by [@Dakshjn002](https://github.com/Dakshjn002).
