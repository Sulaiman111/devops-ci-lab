# devops-ci-lab

[![Python CI Pipeline](https://github.com/Sulaiman111/devops-ci-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/Sulaiman111/devops-ci-lab/actions/workflows/ci.yml)

A small Python project for practising continuous integration with GitHub Actions.

## What it does

`disk_usage_percent(used, total)` in `app.py` returns how full a disk is, as a
percentage rounded to two decimal places.

```python
from app import disk_usage_percent

disk_usage_percent(75, 100)  # 75.0
disk_usage_percent(1, 3)     # 33.33
```

It raises `ValueError` when:

- `total` is zero or negative
- `used` is negative or greater than `total`

## Run it locally

The project uses only the Python standard library, so there is nothing to
install. CI runs on Python 3.12.

```bash
python app.py
python -m unittest discover -s tests -v
```

## CI pipeline

`.github/workflows/ci.yml` runs on every push and pull request to `main`. It
checks the Python syntax, then runs the unit tests.
