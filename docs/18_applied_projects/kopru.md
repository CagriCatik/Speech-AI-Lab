# Köprü

A local voice gateway for A2A agents, with application code exclusively under `src/kopru`. The current implementation is a text/fake foundation: typed ports, conversation state mapping, priority announcements, conservative tool confirmation policy, audio contracts and endpointing. The existing speech experiments remain independent in `notebooks/`.

## Quick start

From the repository root:

```sh
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest -q
kopru chat --fake --pack packs/wissen/pack.yaml
```

Enter "notizen" to exercise the demo. No external actions are executed.

## Status

M0 foundation in progress. Real voice adapters, A2A SDK integration, MCP agent integration, reverse channel, deployment and full benchmark suite are not complete. A local confirmation policy cannot enforce behavior of uncooperative external agents. No measured performance numbers are claimed.

