# SQLite Demo for Termux

## Overview
A tiny Python script that creates a SQLite database, inserts a sample record, and displays all records. Demonstrates local data persistence on Android via Termux.

## Installation
Python 3 and the `sqlite3` module are included in Termux. If missing:

```bash
pkg install python
```

## Initialise the database
```bash
# From the sqlite-demo folder
cd /data/data/com.termux/files/home/sqlite-demo
python app.py init
```

## Show the records
```bash
python app.py show
```

Expected output (example):

```
ID | Name | Value
---|------|------
 1 | example | 42.0
```

## Android compatibility
- Works on Termux‑AX2025 and newer Android versions.
- The database file `database.db` is stored in the script’s directory, which by default is `~/sqlite-demo/`.
- No root access required.

## Troubleshooting
| Issue | Solution |
|---|---|
| `ModuleNotFoundError: No module named 'sqlite3'` | Python 3 is required; install with `pkg install python`. |
| `Permission denied` when reading/writing | Ensure you have write permission on the folder; avoid running from `/data/data/com.termux/files/usr` without proper rights. |
| `database.db` not found | Check that you ran `init` from the correct directory. |

## Reference
- [Python `sqlite3` module](https://docs.python.org/3/library/sqlite3.html)
