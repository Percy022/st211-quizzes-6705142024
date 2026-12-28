# ST211 Automated Software Testing

**Student ID:** 6705142024  
**University:** Siam University  
**Program:** International Information Technology  
**Semester:** 1/2026

My weekly exercises for Automated Software Testing, written in Python with pytest.

## Folder layout

```text
st211-quizzes-6705142024/
├── README.md
├── week1/    Testing basics
├── week2/    Test case design
├── week3/    Assertions and validation
├── week4/    Markers and fixtures
├── week5/    Parameterized and data-driven tests
├── week6/    First steps with mocks
├── week7/    Mock behavior
└── week8/    Unfinished
```

## What I worked on

| Week | What I practised | Try this file | Status |
|---|---|---|---|
| 1 | Assertions and converting Roman numerals | `test_roman.py` | Done |
| 2 | Grades, bank accounts and test independence | `test_independent.py` | Done |
| 3 | Collections, floats, exceptions and a shopping cart | `test_negative.py` | Done |
| 4 | Fixtures, custom markers, skip and xfail | `test_markers.py` | Done |
| 5 | Parameters, fixtures and CSV/JSON test data | `test_param.py` | Needs a fix |
| 6 | Creating a `Mock` and setting return values | `test_mock_basics.py` | Incomplete |
| 7 | `return_value` and `side_effect` | `test_comparison.py` | Needs fixes |
| 8 | Mocking and patching | None yet | Incomplete |

## Setup

```bash
git clone https://github.com/Percy022/st211-quizzes-6705142024.git
cd st211-quizzes-6705142024
python -m pip install pytest
```

## Running tests

Go into one week, then run pytest:

```bash
cd week2
python -m pytest -v
```

To run only the smoke tests in week 4:

```bash
cd week4
python -m pytest -m smoke -v
```

## Reading the output

- **PASSED:** the check succeeded.
- **FAILED / ERROR:** something needs fixing.
- **SKIPPED:** the test was left out on purpose.
- **XFAIL / XPASS:** a test marked as expected to fail did fail, or passed anyway.
