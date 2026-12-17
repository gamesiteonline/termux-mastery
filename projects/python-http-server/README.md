# Python HTTP Server for Termux

## Overview
A tiny Python 3 HTTP server that serves files from the current directory. Useful for sharing files, hosting simple web pages, or testing locally.

## Installation
Python 3 is included in Termux. If you haven't installed it yet:

```bash
pkg install python
```

## Run the server
```bash
# Navigate to the folder you want to share
cd /data/data/com.termux/files/home/your-folder

# Make the script executable (optional)
chmod +x server.py

# Start the server
python server.py
```

## Access the server
Open a browser on your Android device (or another device on the same Wi‑Fi) and go to:

```
http://127.0.0.1:8080
```

or use your device's local IP:

```
http://192.168.x.x:8080
```

## Stop the server
Press `Ctrl+C` in the Termux terminal.

## Android compatibility
- Works on Termux‑AX2025 and newer Android versions.
- Ensure Termux has storage permission if you serve files from `~/storage/`:
  ```bash
  termux-setup-storage
  ```

## Troubleshooting
| Issue | Solution |
|---|---|
| `ModuleNotFoundError: no module named 'http.server'` | Make sure you are using Python 3 (`python3` or `python`). |
| `Address already in use` | Kill any existing process on port 8080: `lsof -ti:8080 | xargs kill` |
| Permission denied | Run Termux as user (no root needed). |

## Reference
- [Python `http.server` documentation](https://docs.python.org/3/library/http.server.html)
