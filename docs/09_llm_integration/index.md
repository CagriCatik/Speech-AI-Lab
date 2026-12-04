# LLM Integration

## Engineering notes

Constrain LLM output with a schema, validate it independently and keep execution outside model adapters. Local backends such as llama.cpp or Ollama should be replaceable.

## Practical investigation

Test malformed JSON, unknown intents, timeouts and unsupported fields.

## Knowledge capture

Add reproducible observations with input format, software/model revision, hardware, configuration and limitations. Distinguish measured results from hypotheses.

Status: introductory notes; detailed tutorials and experiments pending.

## Engineering references

- [Structured local inference](structured_intents.md)
