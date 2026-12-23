# Millimode: every button, for everyone

A button is used by a million people before it is used by its designer
once. If 2% of them cannot find or hit it, that is 20,000 people stuck.
So even the smallest element gets the same care as the database.

## Five questions for every element

Ask them of every button, link, icon, field, menu and popup.

1. **Can everyone see it?** Icons and borders at least 3:1 contrast with
   what is behind them, text at least 4.5:1. Check light mode, dark mode
   and over photos. Never visible only on hover: phones have no hover.
2. **Can everyone find it?** It sits where people already look for it on
   that platform, in the same place on every screen, with a label or an
   icon everyone knows.
3. **Can everyone reach it?** A tap target of at least 44 × 44 px with 8 px
   between neighbours. On phones, inside the safe area (clear of the notch
   and the home bar) and not hidden by the keyboard, a cookie banner or a
   chat bubble.
4. **Can everyone use it?** Mouse, touch, keyboard (Tab to reach,
   Enter or Space to press, Esc to leave), screen reader and voice control.
   Works at 200% zoom and 320 px wide. A double tap never does it twice.
5. **Can everyone understand it?** A plain verb or a well-known icon, an
   accessible name a screen reader says out loud, translated, mirrored in
   right-to-left languages when it points somewhere, and a visible result
   after it is pressed.

## Worked example: the close button on a popup

What looks like "add an X in the corner" is fourteen decisions.

| Decision | Do this | Why, at a million users |
|---|---|---|
| Position | Top-right corner of the popup on the web; top-left in right-to-left languages (`inset-inline-end`). Native apps follow the platform. | People look there first. Arabic, Hebrew and Urdu readers look on the left. |
| Size | A 20 to 24 px icon inside a 44 × 44 px button | Fingers are far bigger than a mouse pointer; small targets get missed, and a popup you cannot close feels like a trap |
| Contrast | At least 3:1, with its own background circle if the popup has a photo | Low vision, sunlight on a phone screen, cheap displays |
| Name | `<button aria-label="Close">`, translated. Not a `div`, not an × character alone | A screen reader otherwise says "times" or nothing |
| Keyboard | Esc closes. Focus moves into the popup when it opens and returns to what opened it when it closes. Visible focus ring | Keyboard and switch users, and anyone who expects Esc to work |
| Other ways out | Click outside the popup and swipe down on phone sheets (unless there is unsaved input); browser Back on phones | Different people try different exits; one dead end is enough to lose them |
| Unsaved input | Ask before discarding, or keep a draft | Closing should never cost someone their typing |
| Scrolling | The button stays visible while the popup scrolls | Long popups on short phones hide it otherwise |
| Timing | Shown immediately, never delayed | A delayed or tiny grey close button is a dark pattern and erodes trust |
| Safe area | Clear of the notch, status bar and home bar | Edge-to-edge phones |
| Zoom | Still visible and usable at 200% zoom | Older users and low vision |
| Motion | Respect `prefers-reduced-motion` on the close animation | Vestibular disorders |
| Result | The popup disappears and stays dismissed (remember it for this visitor) | Reopening a closed popup on every page annoys everyone |
| Test | Phone at 360 px, keyboard only, VoiceOver or TalkBack, dark mode, Arabic | Each test stands for hundreds of thousands of real people |

## Quick rules for common elements

| Element | For everyone |
|---|---|
| Primary button | One per screen, a verb ("Save changes"), disabled with a spinner while working |
| Icon-only button | Accessible name and a tooltip; prefer icon plus text for anything unusual |
| Link | Underlined or clearly styled, text that makes sense alone ("Download the invoice", not "click here") |
| Text field | Visible label above it, correct `type` and `autocomplete`, error next to it in words |
| Dropdown | Native `<select>` unless there is a strong reason; searchable past ~15 options |
| Date and time | Native date inputs on phones; show the time zone when it matters |
| Popup / dialog | Title, close button as above, focus trapped inside while open, never more than one at a time |
| Toast / notification | Announced to screen readers (`aria-live`), stays at least 5 s or until dismissed, never covers the button the user needs next |
| Table | On phones becomes cards or scrolls sideways with a sticky first column |
| Menu / navigation | Same place on every page; the current page is marked; works by keyboard |
| Search | Forgives typos and accents, shows "no results" with a next step |
| Image | Alt text that says what matters; decorative images `alt=""` |
| Video and audio | Captions, no autoplay with sound, controls by keyboard |
| Loading | Skeleton or spinner after ~300 ms, a message if it takes over 10 s |
| Error message | What happened, what to do next, in plain words, without blame |
| Cookie / consent banner | Reject is as easy as accept, never covers the close button or the main action |
