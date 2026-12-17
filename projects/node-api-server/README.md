# Node.js API Server for Termux

## Overview
A minimal Node.js HTTP server that provides a couple of simple endpoints. Ideal for learning how to create APIs on Android with Termux.

## Installation
Termux includes Node.js. If you don't have it:

```bash
pkg install nodejs npm
```

Initialize a project and install (none needed for this tiny server, but good practice):

```bash
cd /data/data/com.termux/files/home
npm init -y
```

## Run the server
```bash
# Navigate to the folder containing index.js
cd /data/data/com.termux/files/home

# Make executable (optional)
chmod +x index.js

# Start the server
node index.js
```

## Access the endpoints
Open a browser or use `curl` in Termux:

- `http://127.0.0.1:3000/` → "Hello from Termux Node.js API!"
- `http://127.0.0.1:3000/api/time` → JSON with ISO timestamp.

## Stop the server
Press `Ctrl+C` in the Termux terminal.

## Android compatibility
- Works on Termux‑AX2025 and newer Android versions.
- No extra permissions required for basic HTTP traffic.
- If you need to bind to a port < 1024, grant superuser rights (not recommended).

## Troubleshooting
| Issue | Solution |
|---|---|
| `command not found: node` | Ensure `pkg install nodejs` was executed and you are using the `node` binary. |
| `EADDRINUSE` | Kill existing process: `lsof -ti:3000 | xargs kill` |
| `ENOTDIR` | Run commands from a valid directory (Termux home). |

## Reference
- [Node.js `http` module docs](https://nodejs.org/api/http.html)
