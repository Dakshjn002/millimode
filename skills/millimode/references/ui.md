# Millimode: UI a million different people can use

A million users means every language, every device, every ability, every
level of comfort with technology. Build the screen so the person who is
least like you can still finish the task.

## Language

- No user-facing string hard-coded in components; keep them in message
  files so they can be translated, even if you ship English first.
- Plurals through the i18n library (`1 item`, `2 items`, and languages with
  more forms), never `count + " items"`.
- Do not build sentences from pieces; word order changes between languages.
- Layout survives text about 40% longer (German) and right-to-left
  (Arabic, Hebrew, Urdu): use logical CSS (`margin-inline-start`), not left/right.
- Fonts that cover the scripts you serve, with a system fallback.
- Plain words. Short sentences. No jargon in errors.

## Formats

- Dates, times, numbers, currency through `Intl` (or the platform's
  equivalent) in the user's locale. Never hand-format `MM/DD/YYYY`.
- Store UTC; show in the user's time zone; say which time zone when it matters.
- Names, addresses and phone numbers differ by country: free-text fields
  and country-aware formats, not US-shaped forms.
- Units and currency follow the user, not the developer.

## Accessibility (WCAG 2.2 AA)

- Every input has a visible label; placeholders are not labels.
- Everything works with the keyboard alone, with a visible focus ring.
- Real buttons and links (`<button>`, `<a>`), not clickable divs.
- Text contrast at least 4.5:1; never meaning by color alone.
- Images have alt text; icons that act have an accessible name.
- Errors are announced and placed next to the field, in words.
- Respects `prefers-reduced-motion` and browser zoom to 200%.
- Tap targets at least 44×44 px.

## Devices and networks

- Works at 360 px wide and on a 4K screen.
- Usable on a slow 3G phone: page weight in hundreds of KB, not tens of MB;
  images sized and lazy-loaded; no blocking on a huge JavaScript bundle.
- Buttons disable while submitting so a double tap does not double-order.
- If the network drops mid-action, say so and let the user retry; never
  lose what they typed.

## Every screen has five states

| State | What to show |
|---|---|
| Loading | Skeleton or spinner after ~300 ms, not a blank page |
| Empty | What this is, and the one action to get started |
| Normal | The data |
| Huge | Pagination or virtual scroll; search and filters; no freeze at 100,000 rows |
| Error | What happened in plain words, and what to do next |

Plus: a permission-denied state and an offline state where they apply.

## Forms

- Validate on the client for speed and on the server for truth.
- Keep what the user typed after an error.
- Mark optional fields, not required ones, when most are required.
- Correct `type` and `autocomplete` attributes so phones show the right
  keyboard and autofill works.
- Destructive actions: undo when possible, confirmation with the item's
  name when not.

## Long and odd content

Test with: a 60-character name, a name in Arabic, an emoji, an empty
optional field, a 10,000-character comment, a number with 12 digits. Text
truncates with a tooltip or wraps; it never breaks the layout.
