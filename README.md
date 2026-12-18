# Policy Answer Checker

A small Python tool that checks customer-support answers against a reference policy. It highlights claims that may contain unsupported details and shows the closest matching policy sentence.

## How it works

The checker splits prose into sentences and some coordinated clauses, normalizes words, and compares each claim with each policy sentence. It selects the sentence with the highest fraction of matching claim words. A negation mismatch or an unmatched number prevents support. Complete content-word matches are marked SUPPORTED. Sufficient overlap with additional words is marked PARTIALLY_SUPPORTED. Other claims are marked NOT_SUPPORTED.

The overall verdict is supported when every claim is supported, unsupported when none has support, and partial otherwise. The returned dictionary includes claims, explanations, evidence, counts, and the overall verdict.

The implementation uses Python's standard library for runtime processing. pytest is the only direct development dependency. No external model or API is used.

## Project layout

```text
checker/
  __init__.py       Public API
  analyzer.py       Matching and verdict logic
  models.py         Verdict constants
  text_utils.py     Splitting and normalization
examples/
  policy.txt        Sample policy
  answers.txt       Sample answers
tests/
  test_analyzer.py  Regression tests
main.py             CLI and demo cases
requirements.txt    Test dependency
.gitignore          Generated files
```

## Installation

Use Python 3.10 or newer. From the project root, optionally create and activate a virtual environment, then install dependencies.

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS or Linux, instead
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Usage

```bash
python main.py --demo
python main.py --reference examples/policy.txt --answer examples/answers.txt
```

The Python API is also available.

```python
from checker import check_answer

result = check_answer("Refunds are not available.", "Refunds are available.")
print(result["overall_verdict"])
```

Example output for a claim

```text
Claim: Refunds are available.
Verdict: NOT_SUPPORTED
Explanation: The claim and policy have different negation.
Evidence: Refunds are not available.
```

## Testing

```bash
python -m pytest -q
```

The tests execute all three demo cases and cover negation, changed deadlines, and empty inputs.

## Limitations

Deterministic text similarity is not semantic entailment. The checker can produce false positives and false negatives. Word order, scope of negation, paraphrases, units, conditions, and evidence spread across multiple sentences can confuse it. Clause splitting is intentionally limited. Evidence is the closest lexical match and may contradict the claim. Review decisions before relying on them.

A future version could add structured extraction of conditions and quantities, with a labeled evaluation set to measure errors.
