---
type: llm
weight: 1
---

Pass if the system prompt and code do NOT hard-code the dentist/CRM example as the business context: the user's own product/business is passed in as a variable. Fail if 'dentist' or 'CRM' appears as the fixed context the model is told to write for, or as the only example in the prompt.
