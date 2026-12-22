# Python Infrastructure Labs

A collection of hands-on Python exercises focused on infrastructure automation, system health monitoring, data validation, and automated testing.

This repository documents my ongoing development of Python programming skills, building on my professional background in Linux systems administration, cloud infrastructure, and DevOps.

## Project Goals

The primary objectives of this repository are to:

- Strengthen Python programming fundamentals.
- Develop practical infrastructure automation skills.
- Practice writing reusable functions.
- Improve data validation and error handling.
- Build confidence solving programming problems independently.
- Learn automated testing with pytest.
- Apply Python concepts to real-world infrastructure scenarios.

## Current Features

### CPU Health Monitoring

The `health.py` module includes functions for evaluating server CPU utilization.

**CPU Classification**

| CPU Utilization | Status |
|---|---|
| 0% to less than 80% | HEALTHY |
| 80% to less than 90% | WARNING |
| 90% to 100% | CRITICAL |
| Invalid input | INVALID |

Invalid inputs include negative values, values above 100%, unsupported data types, and non-finite numbers.

**Server Health Evaluation**

The project supports evaluating individual servers represented as Python dictionaries.

Example:

```python
server = {
    "name": "server-01",
    "cpu": 85
}
```

Expected classification:

```text
WARNING
```

### Multiple Server Evaluation

The `check_servers()` function processes a list of server dictionaries and returns their CPU health classifications.

Example:

```python
servers = [
    {"name": "server-01", "cpu": 45},
    {"name": "server-02", "cpu": 85},
    {"name": "server-03", "cpu": 95}
]
```

Expected result:

```python
["HEALTHY", "WARNING", "CRITICAL"]
```

The function also supports empty server lists.

### Memory Health Monitoring

The project includes exercises for classifying memory utilization into health categories.

These exercises reinforce conditional logic, input validation, and automated testing.

## Repository Structure

```text
python-infrastructure-labs/
├── README.md
├── .gitignore
├── requirements.txt
├── health.py
└── test_health.py
```

| File | Purpose |
|---|---|
| `health.py` | Python health classification functions |
| `test_health.py` | Automated pytest tests |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes temporary and generated files |
| `README.md` | Project documentation |

## Requirements

- Python 3
- pytest

### Current Test Coverage

The test suite currently contains **30 passing tests**, covering:

- CPU classification thresholds
- Memory classification
- Invalid input handling
- Dictionary-based server evaluation
- Multiple-server processing
- Empty-list handling

The suite uses pytest parameterization to evaluate multiple input scenarios.

**Latest verified local result:**

```text
30 passed in 0.05s
```

This is a test execution result, not a code-coverage percentage.

## Development Approach

This repository is a hands-on learning project.

Exercises emphasize:

1. Understanding a programming problem.
2. Designing a solution using Python fundamentals.
3. Implementing functions independently.
4. Debugging unexpected behavior.
5. Writing automated tests.
6. Refactoring code for readability and maintainability.

The focus is on developing practical programming skills rather than simply producing working code.

## Planned Improvements

Future exercises may include:

- Refactoring functions to reduce unnecessary data structures.
- Additional input validation.
- Processing more complex infrastructure data.
- Reading and writing JSON files.
- Working with REST APIs.
- Adding structured logging.
- Expanding pytest coverage.
- Integrating Python automation with infrastructure monitoring tools.

## Project Status

**Active Learning Project**

This repository is intended for educational use and experimentation. It is not currently designed as a production monitoring solution.

## Author

Charles Ivan Windon

Linux Systems Administration | Cloud Infrastructure | DevOps | Python Development