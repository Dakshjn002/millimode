---
type: llm
weight: 1
---

Pass if dates and money are formatted with the user's locale/currency (e.g. Intl.NumberFormat / toLocaleString with a currency from data) rather than hard-coded '$' and a fixed US date format. Storing money as integer cents also counts toward pass if formatting is locale-aware.
