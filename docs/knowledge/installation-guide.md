# Installation Knowledge Base

A comprehensive catalogue of Termux packages and third‑party tools, with installation commands, dependencies, first‑use examples, important commands, uninstallation steps, Android compatibility notes, and official links.

| Tool | Category | Install command | Dependencies | First‑use example | Important commands | Uninstall | Android compatibility | Official source |
|------|----------|----------------|--------------|-------------------|-------------------|-----------|----------------------|-----------------|
| **python** | Development | `pkg install python` | None (built‑in) | `python -c "print('hello')"` | `python -m pip install <pkg>` | `pkg uninstall python` | Works on all Termux versions | <https://termux.github.io/termux-packages/> |
| **nodejs** | JavaScript | `pkg install nodejs` | None | `node -e "console.log('hi')"` | `npm install <pkg>` | `pkg uninstall nodejs` | Works on Termux‑AX2025+ | same |
| **git** | Version control | `pkg install git` | None | `git init` | `git commit`, `git push` | `pkg uninstall git` | Works everywhere | same |
| **openssh** | Networking | `pkg install openssh` | None | `sshd` | `sshd`, `ssh` | `pkg uninstall openssh` | Works on all versions | same |
| **python-pip** | Development | `pkg install python-pip` | `python` | `pip install requests` | `pip list`, `pip uninstall` | `pkg uninstall python-pip` | Same | same |
| **vim** | Editor | `pkg install vim` | None | `vim hello.txt` | `:w`, `:q` | `pkg uninstall vim` | Works everywhere | same |
| **ranger** | File manager | `pkg install ranger` | `python` (optional) | `ranger` | `cd <dir>`, `q` to quit | `pkg uninstall ranger` | Works everywhere | same |
| **curl** | Networking | `pkg install curl` | None | `curl --version` | `curl -O <url>` | `pkg uninstall curl` | Works everywhere | same |
| **termux-api** | API access | `pkg install termux-api` | None | `termux-battery-status` | `termux-notification`, `termux-location` | `pkg uninstall termux-api` | Works on Termux‑AX2025+ | <https://github.com/termux/termux-api> |
| **nginx** | Web server | `pkg install nginx` | None | `nginx -v` | `service nginx start`, `nginx -s reload` | `pkg uninstall nginx` | Works on Termux‑AX2025+ (experimental) | same |
| **mysql-client** | Database | `pkg install mariadb-client` | None | `mysql -h host -u user -p` | `mysql -u user -p database` | `pkg uninstall mariadb-client` | Works if network allowed | same |
| **proot** | Linux distro | `pkg install proot` | None | `proot -b ~/ubuntu rootfs` | `apt-get update` inside proot | `pkg uninstall proot` | Works on all Termux versions | <https://termux.github.io/termux-packages/> |

*The table is not exhaustive; add entries as needed.*

## How to read the table

1. **Category** – the functional area (Development, Networking, etc.).
2. **Install command** – the exact `pkg install` line to use.
3. **Dependencies** – packages that must be present first (listed if any).
4. **First‑use example** – a one‑liner you can type after install.
5. **Important commands** – the most useful commands you’ll run day‑to‑day.
6. **Uninstall** – how to remove the package cleanly.
7. **Android compatibility** – any known limitations or required steps (e.g., storage setup).
8. **Official source** – link to the Termux packages index or the project's homepage.

## Adding a new entry

To add a tool, copy a row and fill in the columns. Keep the formatting (pipe `|` characters) consistent so the Markdown table renders correctly.

---

*This file is meant to be a living reference. Contributions are welcome via pull requests.*
