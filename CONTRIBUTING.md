# Contributing

Use synthetic examples and identify the customer workflow each contribution represents. For a new evaluation case, document the expected decision and citation. If a case changes expected behavior, explain the policy choice in your pull request.

Run these checks from the repository root:

```bash
python -m unittest discover -s tests -v
python -m fde evaluate
```

For a first contribution, propose an ambiguous operator request, explain the expected human handoff, and add it to the evaluation fixture. Keep separately held-out cases outside changes used to tune the candidate.
