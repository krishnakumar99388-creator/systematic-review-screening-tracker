# Systematic Review Screening Tracker

A small Python tool for tracking title and abstract screening. See how many records still need a decision and which exclusion reasons occur most often.

## Try it

Download and extract the project. Open a terminal in the extracted folder and run the following command with Python 3.8 or newer. No external packages are required.

```sh
python screening.py sample.csv
```

The eight fictional records produce this summary.

```text
Decided: 6/8 (75.0%)
Include      3
Exclude      3
Maybe        1
Pending      1

Exclusion reasons
   2  Wrong population
   1  Wrong intervention
```

## Use your own data

Make a local copy of sample.csv named review.csv and replace the example rows. Keep one row per record and use the following columns.

| Column | What to enter |
| --- | --- |
| id | A unique record identifier |
| decision | include, exclude, maybe, or pending. Blank means pending. |
| reason | One primary reason for exclusion. A missing reason appears as Unspecified. |

Run `python screening.py review.csv`. Only include and exclude count as decided. Include means advance to full-text assessment. The tool summarizes manual decisions and does not determine eligibility.

Keep real review data private. Only the synthetic sample belongs in the public repository.

## Tests

Run `python -m unittest -v` to check counting, missing reasons, invalid decisions, duplicate IDs and empty input.
