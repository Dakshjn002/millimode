---
type: llm
weight: 1
---

Pass if the system prompt and code do NOT hard-code the candle example as the product context: the seller's own product details are passed in as variables. Fail if candles, soy wax or the example sentence appear as the fixed context the model writes for, or as the only example in the prompt.
