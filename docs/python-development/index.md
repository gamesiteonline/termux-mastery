# Python Development

## Overview
Termux provides a full Python 3 environment. This section covers installation, virtual environments, common development tasks, and useful packages.

## Installation
```bash
pkg install python
```

## Virtual Environment
```bash
# Install pip and venv if not already present
pkg install python-pip

# Create a virtual environment
python -m venv myenv

# Activate
source myenv/bin/activate

# Deactivate
deactivate
```

## Hello World Example
```python
print("Hello from Termux Python!")
```

## Useful Packages
```bash
pkg install numpy pandas matplotlib sympy requests beautifulsoup4
```

## Running a Simple Web Server
```bash
python -m http.server 8080
```

## Accessing the Server
Open a browser on your Android device or another machine on the same Wi‑Fi to:

```
http://127.0.0.1:8080
```

## Troubleshooting
| Issue | Solution |
|---|---|
| `ModuleNotFoundError` | Ensure the package is installed via `pkg install <pkg>` or `pip install <pkg>`. |
| `Permission denied` when writing to `/data/data/...` | Use `termux-setup-storage` and write to `~/storage/shared/`. |
| `python: command not found` | Termux aliases `python` to `python3`; use `python3` if needed. |

## References
- [Python official documentation](https://docs.python.org/3/)
- [Termux Python package](https://github.com/termux/python-termux)
