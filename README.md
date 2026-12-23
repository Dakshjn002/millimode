<p align="center">
  <img src="assets/logo.png" width="128" alt="Millimode logo: 1M users stamp">
</p>

<h1 align="center">Millimode</h1>
<h3 align="center">The 1 Million User Skill</h3>
<p align="center"><b>Built for a million users. Not for one example.</b></p>

<p align="center">
A skill and plugin for Claude, ChatGPT, Codex, Cursor, Gemini, Copilot and every AI coding tool.<br>
It makes the AI design and build every feature for a million different people, not for the one example you typed.
</p>

---

## The problem

You ask the AI for a feature and give one example:

> "Add a keyword search. For example, I search *book meetings*."

The AI builds exactly that. *Book meetings* ends up baked into the prompt.
It works for your test account with three rows, in English, on your laptop.

Then real users arrive: a clinic in Spain, a shop in India, someone on a
cheap phone with a slow network, someone using a screen reader, someone
with 100,000 rows, and a bot hammering the login. The feature fails for
them, and nobody noticed, because the AI only ever pictured **you**.

## What Millimode does

With Millimode installed, before writing code the AI runs a **million-user pass**:

| # | Step | What the AI checks |
|---|---|---|
| 1 | **Strip the example** | Your example is a test case, never hard-coded in code, prompts or placeholders |
| 2 | **Meet six users** | Another country and language (one right-to-left), an empty new account, a huge account, a slow phone, a screen reader, an attacker |
| 3 | **Do the math** | Requests a second at peak, database size a year, cost a month, and every shared limit (API quotas, AI budget, email sending, connections) |
| 4 | **Data** | Every table owned and scoped, indexes, pagination, safe migrations, UTC times, money as integers |
| 5 | **Sign-in** | Verified email, hashed passwords, rate-limited login and reset, secure sessions, real account deletion |
| 6 | **Safety** | Input validation, a permission check on every request, secrets, abuse limits, privacy law (GDPR, India DPDP, CCPA) |
| 7 | **UI for everyone** | Translatable text, right-to-left, local dates and money, keyboard and screen reader, 360 px phones, loading, empty, error and huge states |
| 8 | **Failure** | Timeouts, retries, no double charges, background jobs, a clear message instead of a blank page |

Then it ends every feature with the **Millimode stamp**:

```
Millimode stamp
✅ Handled: search works in any language; results scoped to the user's own products; paginated
⚠️ Limits: YouTube API key allows 100 searches a day for the whole platform
   (10,000 units ÷ 100 a search). Breaks at ~100 daily users. Fix: cache results 24 h,
   move to each user's own key past 1,000 users.
❓ Your call: pay for a higher YouTube quota, or require users to bring their own key?
🔍 Verified: unit tests, type check · Not verified: no live run with real users
```

### What it never does

It **never resizes your servers, changes your hosting or database plan,
buys anything, deletes or migrates production data, or emails real users
on its own.** It works out what you need, warns you with numbers, and asks.
The decision stays with you.

```
⚠️ Database: `events` grows ~7 TB a year at 1M users (50 a day × 200 bytes).
   Your plan holds 100 GB. Fix: keep 90 days raw + daily rollups (~80 GB),
   when you pass ~50,000 daily users. Your call: how long to keep raw events.
```

### And it does not over-build

Design for a million, build for the numbers. 1M users is about 350
requests a second at peak: a few ordinary servers and one well-indexed
database, not microservices. Millimode adds a cache, a queue or sharding
only when the math says so, and tells you the threshold for the rest.

---

## Install

Pick your tool. Every install takes under a minute.

### Claude Code (Mac, Windows, Linux)

In Claude Code, send these as **two separate messages**:

```
/plugin marketplace add Dakshjn002/millimode
```
```
/plugin install millimode@millimode
```

Or from your terminal (Mac Terminal, Windows PowerShell, Linux shell):

```bash
claude plugin marketplace add Dakshjn002/millimode
claude plugin install millimode@millimode
```

Start a new session. You will see Millimode load at startup, and it stays on
for every feature. On Windows, Claude Code runs the startup hook through Git
Bash, which Claude Code already needs.

**Claude desktop app (Code tab):** it has no `/plugin` command. Open
Customize, click **+** next to personal plugins, choose *Create plugin and add
marketplace*, then *Add from repository*, and enter
`https://github.com/Dakshjn002/millimode`.

### Claude.ai (web, desktop and mobile apps)

1. Download **`millimode.zip`** from the [latest release](https://github.com/Dakshjn002/millimode/releases/latest).
2. In Claude, open **Settings → Capabilities**, make sure *Code execution and file creation* is on.
3. Under **Skills**, click **Upload skill** and choose `millimode.zip`.
4. Optional: upload `millimode-review.zip` the same way for full reviews.

Claude now uses Millimode whenever you ask it to build or plan a feature.
In a team plan, an owner can add it for the whole organization.

### ChatGPT

ChatGPT has no plugins of this kind, so you give it Millimode as instructions:

**Option A: a Custom GPT (best, reusable, shareable)**

1. Go to **Explore GPTs → Create → Configure**.
2. Name it *Millimode*. Paste the whole of [`AGENTS.md`](AGENTS.md) into **Instructions** (it fits the 8,000-character limit).
3. Under **Knowledge**, upload the five files from [`skills/millimode/references/`](skills/millimode/references/).
4. Save. Share the link with your team if you like.

**Option B: a Project**

Create a Project, open **Instructions**, and paste [`AGENTS.md`](AGENTS.md).
Every chat in that project now runs in Millimode.

### OpenAI Codex (CLI and desktop app)

```bash
codex plugin marketplace add Dakshjn002/millimode
codex
```

Open `/plugins`, select the Millimode marketplace and install Millimode.
Restart the desktop app after installing.

Or, with no plugin, for every project: copy [`AGENTS.md`](AGENTS.md) to
`~/.codex/AGENTS.md` (Mac/Linux) or `%USERPROFILE%\.codex\AGENTS.md` (Windows).

### Any agent that reads skills (Claude Code, Codex, Cursor, Copilot, OpenCode and more)

```bash
npx skills add Dakshjn002/millimode
```

### Gemini CLI

```bash
gemini extensions install https://github.com/Dakshjn002/millimode
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add Dakshjn002/millimode
copilot plugin install millimode@millimode
```

### Cursor, Windsurf, Cline, Kiro, Copilot in VS Code

Copy one rules file into your project. Run it from your project folder.

| Tool | Mac / Linux | Windows (PowerShell) |
|---|---|---|
| Cursor | `mkdir -p .cursor/rules && curl -fsSL https://raw.githubusercontent.com/Dakshjn002/millimode/main/.cursor/rules/millimode.mdc -o .cursor/rules/millimode.mdc` | `mkdir -Force .cursor\rules; iwr https://raw.githubusercontent.com/Dakshjn002/millimode/main/.cursor/rules/millimode.mdc -OutFile .cursor\rules\millimode.mdc` |
| Windsurf | `mkdir -p .windsurf/rules && curl -fsSL https://raw.githubusercontent.com/Dakshjn002/millimode/main/.windsurf/rules/millimode.md -o .windsurf/rules/millimode.md` | `mkdir -Force .windsurf\rules; iwr https://raw.githubusercontent.com/Dakshjn002/millimode/main/.windsurf/rules/millimode.md -OutFile .windsurf\rules\millimode.md` |
| Cline | `mkdir -p .clinerules && curl -fsSL https://raw.githubusercontent.com/Dakshjn002/millimode/main/.clinerules/millimode.md -o .clinerules/millimode.md` | `mkdir -Force .clinerules; iwr https://raw.githubusercontent.com/Dakshjn002/millimode/main/.clinerules/millimode.md -OutFile .clinerules\millimode.md` |
| Kiro | `mkdir -p .kiro/steering && curl -fsSL https://raw.githubusercontent.com/Dakshjn002/millimode/main/.kiro/steering/millimode.md -o .kiro/steering/millimode.md` | `mkdir -Force .kiro\steering; iwr https://raw.githubusercontent.com/Dakshjn002/millimode/main/.kiro/steering/millimode.md -OutFile .kiro\steering\millimode.md` |
| Copilot (VS Code) | `mkdir -p .github && curl -fsSL https://raw.githubusercontent.com/Dakshjn002/millimode/main/.github/copilot-instructions.md -o .github/copilot-instructions.md` | `mkdir -Force .github; iwr https://raw.githubusercontent.com/Dakshjn002/millimode/main/.github/copilot-instructions.md -OutFile .github\copilot-instructions.md` |

If your project already has a `copilot-instructions.md` or `AGENTS.md`, paste
Millimode's text at the end instead of overwriting it.

### Anything else (Aider, Zed, OpenCode, Jules, any chat AI)

Most AI tools read an `AGENTS.md` in the project root. Copy
[`AGENTS.md`](AGENTS.md) there, or paste it into the tool's custom instructions.

---

## Use it

Once installed, you do nothing. Ask for features as usual; Millimode runs
the million-user pass and ends with the stamp.

| You type | What happens |
|---|---|
| any feature request | The million-user pass, then the code, then the stamp |
| `/millimode` | Turn it on, or remind the AI to apply it now |
| `/millimode-review` | Review the current changes (or a file, PR or whole app) as if a million users were about to use it |
| "will this scale to a million users?" | A full review with numbers |
| "stop millimode" / "normal mode" | Turn it off for this session |

In Claude Code the commands may show as `/millimode:millimode` and
`/millimode:millimode-review`.

## What is inside

```
skills/millimode/SKILL.md            the core rules (the one source of truth)
skills/millimode/references/         deep checklists the AI loads when needed
  database.md   tables, indexes, size warnings, safe migrations, connections
  auth.md       sign up, log in, sessions, reset, roles, delete account
  ui.md         languages, right-to-left, accessibility, devices, five screen states
  security.md   permissions, input, abuse, AI prompt injection, secrets, privacy law
  scale.md      load math, shared quotas, cost, background jobs, failure, deploys
skills/millimode-review/SKILL.md     the review skill
hooks/                               Claude Code: turns Millimode on at every session start
AGENTS.md, .cursor/, .windsurf/, .clinerules/, .kiro/, .github/   the same rules for every other tool
```

## Why

Software is no longer built for one office. An app made this weekend can
reach people in every country, language and income by next month. AI makes
building faster, but it pictures one user: the person typing. Millimode
makes it picture everyone, so what we build works for all of society, not
only for the people who look like its makers.

## Uninstall

- Claude Code: `/plugin uninstall millimode@millimode`
- Claude.ai: Settings → Capabilities → Skills → remove Millimode
- Rules files: delete the file you copied

## Contributing

Ideas, new checks and translations are welcome. Edit
`skills/millimode/SKILL.md` (the source), run `sh scripts/sync.sh` to update
every tool's rules file, and open a pull request. CI checks they match.

Also searched for as the **1 Million User Plugin**, million-user mode,
production-ready mode, and scale-ready AI coding rules.

## License

[MIT](LICENSE) © Daksh Jain
