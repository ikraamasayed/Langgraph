# Contributing to LangGraph Experiments

This repository contains independent learning experiments — not a unified application.  
Contributions to individual experiments are welcome.

## Experiment-Specific Guidelines

Each experiment (`Agent1.py`, `ReAct.py`, `MY_RETRIEVER.py`, etc.) is standalone.  
When contributing:

1. **Pick one experiment** — don't try to "unify" them unless discussed first
2. **Preserve independence** — avoid adding cross-experiment dependencies
3. **Document your env vars** — add any new ones to `.env.example` and README

## Code Style

- Python: PEP 8, `black`, `ruff`
- Type hints encouraged (TypedDict for graph state)
- Conventional Commits

## Adding a New Experiment

1. Create a new script: `my_experiment.py`
2. Add a section to README.md under "Experiments and Projects"
3. Document required env vars in `.env.example`
4. List dependencies needed

## Testing

Currently no tests exist. Adding tests for any experiment is a high-value contribution.

## Questions?

Open an issue with the `question` label.
