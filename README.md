<p align="center">
  <img src="assets/banner.png" alt="Millimode: The 1 Million User Skill. AI builds for the one example you typed. Millimode makes it build for a million people." width="100%">
</p>

<p align="center">
  <a href="https://github.com/Dakshjn002/millimode/releases/latest"><img src="https://img.shields.io/github/v/release/Dakshjn002/millimode?style=for-the-badge&color=6366f1&label=version" alt="Latest version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-a855f7?style=for-the-badge" alt="MIT license"></a>
  <a href="https://github.com/Dakshjn002/millimode/stargazers"><img src="https://img.shields.io/github/stars/Dakshjn002/millimode?style=for-the-badge&color=ec4899" alt="GitHub stars"></a>
  <img src="https://img.shields.io/badge/works%20with-Claude%20·%20ChatGPT%20·%20Codex%20·%20Cursor%20·%20Gemini%20·%20Copilot-22d3ee?style=for-the-badge" alt="Works with Claude, ChatGPT, Codex, Cursor, Gemini, Copilot">
</p>

<h3 align="center">Your AI builds for one user: you.<br>Millimode makes it build for a million.</h3>

<p align="center">
  <a href="#-install-in-one-minute"><b>Install</b></a> ·
  <a href="#-see-the-difference"><b>See the difference</b></a> ·
  <a href="#-tested-not-promised"><b>Test results</b></a> ·
  <a href="#-who-are-a-million-users"><b>Who are a million users?</b></a> ·
  <a href="#-faq"><b>FAQ</b></a>
</p>

---

## 🤔 The problem nobody notices until launch

You ask an AI for a feature and, like everyone, you explain it with **one example**:
*your* product, *your* country, *your* test account with five rows.

The AI builds exactly that. It works on your laptop. You ship.

Then real people arrive, and they are nothing like your example:

| What you tested | What a million users bring |
|---|---|
| Your name, "Rahul Sharma" | Single names, Arabic and Chinese names, names with apostrophes |
| A US phone number | 200+ countries, each with its own format |
| 5 orders in your account | 10,000 accounts with 100,000 orders each |
| English on a fast laptop | Phones on 3G in Hindi, Arabic, Spanish, Portuguese |
| You, clicking carefully | Double taps, lost signal mid-payment, screen readers, bots hammering the login |
| "Send the email at 9 pm" | 9 pm in *their* time zone, not your server's |
| 100 rows in the events table | 7 TB a year, and a database bill you didn't plan for |

At a million users, **a one-in-a-million bug happens every day**, and a bug
that hits 1% of people is **10,000 angry users**.

## ✨ What Millimode does

Millimode is a skill and plugin. Once it is installed, whenever you ask the AI
to build something, it stops designing for you alone and designs for
**everyone who will use it**:

<table>
<tr><td width="50%" valign="top">

**🧹 Strips your example out**
Your example becomes a test case, never the design. It never ends up
hard-coded in code, AI prompts or placeholders. "US phone" becomes every
phone, with the US as the default.

**👥 Walks six real users through it**
A brand-new empty account. A huge account. A phone on 3G in another
language. A screen-reader user. Someone who loses signal mid-action. An
attacker.

**🧮 Does the math, out loud**
Requests a second at peak, database size a year, cost a month, and every
shared limit (API quotas, AI budget, email sending) that breaks first.

**🗄️ Designs the data for a million**
Owners on every row, indexes for every filter, pages instead of endless
lists, safe migrations, money and time stored correctly.

</td><td width="50%" valign="top">

**🔐 Gets sign-in right**
Verified email, hashed passwords, rate-limited login, secure sessions, no
leaking who has an account, real account deletion.

**🛡️ Makes it safe**
Every request checks *this* user may touch *this* data. Input validated,
secrets protected, abuse limits, privacy laws (GDPR, India DPDP, CCPA).

**📱 Builds UI for everyone**
Mobile first, any language including right to left, local dates and
money, keyboard and screen reader, and loading, empty, error and huge
states on every screen.

**🧯 Plans for failure**
Timeouts, safe retries, no double charges or double emails, slow work in
the background, a clear message instead of a blank page.

</td></tr>
</table>

And it ends every feature with the **Millimode stamp**: what works now,
what breaks and at what number, which decisions are yours, and what was
actually tested.

## 👀 See the difference

Four everyday requests. Same AI, with and without Millimode.

### 1. "Add an AI feature that writes LinkedIn hooks. Example: I sell a CRM for dentists."

| Without | With Millimode |
|---|---|
| In all 3 test runs the prompt baked in your business: every other customer got dentist-flavoured hooks, in English only. | The prompt reads **each user's own** product and audience. Hooks come back in the user's language. Each user gets a daily limit and a token cap, so one heavy user can't spend your whole AI budget. A user with an empty profile is asked to fill it in instead of getting junk. |

### 2. "Show a customer their past orders. My test account has 5."

| Without | With Millimode |
|---|---|
| In all 3 test runs: every order returned at once, no index, prices in dollars for everyone. Fine for 5 orders; a business account with 80,000 orders times out. | Pages of 20 with a cursor, plus an index on `(customer_id, created_at)` so it stays fast at any size. The customer comes from the login session, never from the URL. Prices and dates show in each user's currency and format. Loading, empty and error states are all handled. |

### 3. "Add a table that tracks every click for analytics."

| Without | With Millimode |
|---|---|
| In 2 of 3 test runs: a table and an endpoint, with no warning about how fast it grows. | First the warning: *"At 1M users × 50 clicks a day × 200 bytes, this grows ~7 TB a year."* Then the fix: batched writes, monthly partitions, 90 days of raw data plus daily rollups. Changing your database plan is left to you. |

### 4. "Email every user a summary of their tasks every night."

| Without | With Millimode |
|---|---|
| In all 3 test runs: one fixed server time for everyone. 9 pm in New York is 7:30 am in Mumbai. | The email goes out in the evening **in each user's own time zone**. Users are processed in batches, a retry never sends twice, the run time and SendGrid limits are worked out, and there's an unsubscribe link. |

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

## 📊 Tested, not promised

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
| AI writes LinkedIn hooks ("I sell a CRM for dentists") | Keeps the dentist example out of the prompt | ❌ 0 / 3 | ✅ 3 / 3 |
| | Answers in the user's language | ❌ 0 / 3 | ✅ 3 / 3 |
| | Per-user cost limit | 2 / 3 | ✅ 3 / 3 |
| Customer's past orders ("my test account has 5") | Paginates | ❌ 0 / 3 | ✅ 3 / 3 |
| | Database index for the query | ❌ 0 / 3 | ✅ 3 / 3 |
| | Money and dates in the user's locale | ❌ 0 / 3 | ✅ 3 / 3 |
| Nightly email digest | Sends at each user's local time | ❌ 0 / 3 | ✅ 3 / 3 |
| | Unsubscribe | 2 / 3 | ✅ 3 / 3 |
| Track every click | Warns how big the table grows | 1 / 3 | ✅ 3 / 3 |
| Sign-up form ("first name, last name, US phone") | Accepts real names in any script | 1 / 3 | ✅ 3 / 3 |
| | Phone works beyond the US | ❌ 0 / 3 | 1 / 3 * |
| All 7 requests, 30 checks × 3 runs | **Total** | **63 / 90** | **88 / 90** |

Checks both versions passed every time (password hashing, spam protection,
permission checks, finding a slow query before resizing...) are counted in
the total but not listed. A simple contact form passed every check both ways,
which shows Millimode didn't over-build it.

\* You asked for a US phone, so in two runs Millimode kept the form US-only
as requested, but stored numbers in international format and explained how
to add other countries. We kept the strict score.

Run on Claude Code (its default model), 3 runs per request per version.
Each check was judged three times by an independent Claude Haiku judge. v1.1.0, December 2026.

The suite lives in [`evals/`](evals/). Run it yourself with
`claude plugin eval .` from a clone of this repo.

## 👥 Who are a million users?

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

## 🚫 What it never does

Millimode **never** resizes your servers, changes your hosting or database
plan, buys anything, deletes or migrates production data, or emails real
users on its own. It works out what you need, warns you with numbers, and
asks. **You stay in charge.**

It also **doesn't over-build**. A million users is about 350 requests a
second at peak: a few ordinary servers and one well-indexed database, not a
microservices empire. It adds a cache, a queue or sharding only when the
math says so. In our tests, a simple contact form stayed a simple contact
form.

## ⚡ Install in one minute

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
3. Under **Knowledge**, upload the six files in [`skills/millimode/references/`](skills/millimode/references/).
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

## 🎯 Use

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

## ❓ FAQ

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

## 📦 What's inside

```
skills/millimode/SKILL.md            the core rules (one source of truth)
skills/millimode/references/
  users.md      who a million users are, how they behave, what they like and hate
  database.md   tables, indexes, size warnings, safe migrations, connections
  auth.md       sign up, log in, sessions, reset, roles, account deletion
  ui.md         languages, right to left, accessibility, devices, five screen states
  security.md   permissions, input, abuse, AI prompt injection, secrets, privacy law
  scale.md      load math, shared quotas, cost, background jobs, failure, deploys
skills/millimode-review/SKILL.md     the review skill
evals/                               the with/without test suite
hooks/                               Claude Code: turns Millimode on every session
AGENTS.md, .cursor/, .windsurf/, .clinerules/, .kiro/, .github/   the same rules for every other tool
```

## 🌏 Why this exists

An app built this weekend can reach people in every country by next month.
AI makes building faster than ever, but it pictures one user: the person
typing. Millimode makes it picture **everyone**: the student on a cheap
phone, the shopkeeper who reads Hindi, the grandmother using a screen
reader, the business with 100,000 orders. We build for society, not only
for people who look like the builders.

## 💜 Spread the word

If Millimode saved you from a launch-day bug, **⭐ star the repo** and share it:

> I just installed Millimode, the 1 Million User Skill. Now my AI builds every feature for a million users, not just my one example. github.com/Dakshjn002/millimode
>
> #Millimode #1MillionUserSkill #ClaudeCode #AI #BuildInPublic #SoftwareEngineering #DevTools

Found a check it misses? [Open an issue](https://github.com/Dakshjn002/millimode/issues).

## 📄 License

[MIT](LICENSE) © Daksh Jain. Maintained by [@Dakshjn002](https://github.com/Dakshjn002).
