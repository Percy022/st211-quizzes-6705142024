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
├── week5/    Parameterized testing
├── week6/    Data-driven testing and first mocks
├── week7/    Mock behavior
├── week8/    Mocking and patching
└── week9/    Code coverage
```

## What I worked on

| Week | What I practised | Try this file | Status |
|---|---|---|---|
| 1 | Assertions and converting Roman numerals | `test_roman.py` | Passing |
| 2 | Grades, bank accounts and test independence | `test_independent.py` | Passing |
| 3 | Collections, floats, validation and a shopping cart | `test_negative.py` | Passing |
| 4 | Fixtures, custom markers, skip and xfail | `test_markers.py` | Passing |
| 5 | Running one test with many inputs | `test_param.py` | Factorial tests failing |
| 6 | CSV/JSON test data, parameterized fixtures and `Mock` | `test_csv_driven.py` | Passing |
| 7 | `return_value` and `side_effect` | `test_comparison.py` | 3 tests failing |
| 8 | Patching, retries and verifying calls | `test_retry.py` | Passing |
| 9 | Coverage for access control and shipping | `test_shipping_complete.py` | Passing |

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
