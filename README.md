# Speech AI Lab

An English-language engineering knowledge base for audio signal processing, speech recognition, speech synthesis, spoken language understanding and conversational systems.

## Start here

- [Knowledge base](docs/index.md)
- [Engineering roadmap](docs/roadmap.md)
- [Contribution and publication rules](CONTRIBUTING.md)

## Local documentation

```sh
python -m venv .venv
# Activate the virtual environment for your platform.
python -m pip install -r requirements-docs.txt
zensical serve
```

Run `zensical build` to generate the static site.

The initial milestone is documentation-first. Examples, benchmarks and model adapters are added incrementally; planned components are not claimed as implemented. Only public references, original examples and appropriately licensed or synthetic data belong here.

## Experimental notebooks

See [the notebook laboratory](notebooks/README.md). Install `requirements-notebooks.txt` in a dedicated environment, then launch `jupyter lab`. Synthetic experiments are executed in GitHub Actions; local-model benchmarks require user-provided models and are excluded from automated execution.

The [audio quality assessment chapter](docs/15_evaluation_and_metrics/audio_quality_assessment.md) covers signal defects, reference-free diagnostics and controlled validation experiments.

## Köprü application

The only application source package is `src/kopru`. See [Köprü documentation](docs/18_applied_projects/kopru.md) for the initial fake-mode quick start and implementation status.
