# Structured local inference

Treat llama.cpp or another LLM backend as a semantic adapter. Input is a transcript and bounded context; output is a validated intent candidate. Model output is untrusted data, not executable code.

Example JSON contract:

```json
{"intent":"set_destination","slots":{"city":"Munich","place":"central station"}}
```

Define allowed intents, required fields and slot types. Reject unknown actions, malformed JSON, extra fields where prohibited and missing required slots. A constrained decoder can help generate valid syntax but cannot guarantee semantic correctness.

A dialog resolver owns context and clarification. For example, a city followed by a station name may complete a destination request; do not overwrite unrelated slots on a new intent. Reset context on explicit cancellation. Apply deterministic validation before dispatching any external action.

Test timeout, partial output, invalid schema, ambiguous requests and unsupported actions with fake inference. Keep agentic feedback separate from execution and use only synthetic action handlers in public examples.

Reference: [llama.cpp](https://github.com/ggml-org/llama.cpp).

## Status

Engineering reference derived from general speech-system design and prior practical work. Example values are illustrative; no benchmark results are asserted.
