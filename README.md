# Python Library Management

A local CLI for adding books, listing inventory, checking books out, and returning them, backed by JSON.

## Objective
Practice state transitions, validation, and local persistence.

## Technologies Used
Python 3.10+ standard library (`argparse`, `json`, `pathlib`).

## Requirements
Python 3.10+; no third-party dependencies.

## Working Principle
Each book has a unique ID and title. A book may be checked out once; return requires an active checkout. JSON changes are written via a temporary file and atomic replacement.

## Implementation
Domain operations are in `src/library.py`; CLI commands are add/list/checkout/return.

## Execution Instructions
`python src/library.py add B1 "Signals and Systems"`; `python src/library.py checkout B1`; `python src/library.py list`. Use `--file catalog.json` to select storage. Tests: `python -m unittest discover -s tests -v`.

## Circuit Diagram
Not applicable: software application.

## Results and Output
The example commands change a local file; no catalog data is preloaded.

## Applications
Learning simple inventory and borrowing workflows.

## Future Improvements
Add borrower records, due dates, and a transactional database.
