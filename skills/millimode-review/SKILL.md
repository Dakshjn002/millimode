---
name: millimode-review
description: >
  Review code, a diff, a pull request or a whole app as if a million
  different users were about to use it. Finds what breaks for users who are
  not the example: hard-coded examples, missing indexes and pagination,
  tables that grow too big, shared quotas, sign-in and permission holes,
  untranslatable or inaccessible UI, and missing failure handling. Use when
  the user says "millimode review", "review for a million users", "is this
  production ready", "will this scale", or asks for a scale or launch review.
license: MIT
---

# Millimode review

Review the target (the current diff by default, or the files, PR or app the
person names) against the million-user pass in the `millimode` skill and its
references. Read the code first; trace the real flow end to end.

Report only real findings, most severe first, one per line:

```
<file>:<line> [<area>] <what breaks> → for <which users / at what number>. Fix: <smallest fix>.
```

Areas: `example` (the request's example baked in), `data`, `auth`,
`safety`, `ui`, `scale`, `failure`, `cost`. For `ui`, test every element,
even a close button, against the five questions: can everyone see it, find
it, reach it, use it and understand it (`references/components.md`).

Severity order: data loss or leak > security hole > breaks for a whole
group of users (a country, a language, a device) > breaks at a number you
can name > slow or costly.

Then end with the Millimode stamp (handled, limits with numbers, the
person's calls, verified and not verified). If nothing breaks:
"Stamped. Ready for a million." Never resize servers, change plans or
touch production while reviewing.
