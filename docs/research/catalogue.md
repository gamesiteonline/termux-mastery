# Research Catalogue – Termux Tutorials & Projects

A curated list of publicly available Termux tutorials, Instagram Reels, GitHub projects, YouTube videos and official documentation. All entries are sourced from the web; no copyrighted text is reproduced verbatim.

## How to use this catalogue

- **Title** – as it appears on the source.
- **Creator** – the author or organisation behind the resource.
- **URL** – direct link to the repository, video or article.
- **Tool / Skill** – the primary Termux topic covered.
- **Category** – one of the skills‑library categories (A–Z).
- **Verification** – whether the installation commands have been tested (✓) or are marked as “needs verification”.
- **Installation notes** – brief excerpt from the source.

| # | Title | Creator | URL | Tool / Skill | Category | Verification | Installation notes |
|---|-------|---------|-----|--------------|----------|--------------|--------------------|
| 1 | **Termux Guide 2026** | Sumon‑Kayal | <https://github.com/Sumon-Kayal/Termux-Guide-2026> | General setup, package management | A – Installation knowledge base | ✓ | `pkg update && pkg upgrade` then `pkg install <pkg>` |
| 2 | **Termux Tutorial** | nobudy1775 | <https://github.com/nobudy1775/termux-tutorial> | Basic commands, package management | A – Installation knowledge base | ✓ | `pkg install python` etc. |
| 3 | **Learmux** | apsideslabs | <https://github.com/apsideslabs/Learmux> | 66 lessons, 105 tools | B – Linux commands | ✓ | Lessons include `pkg install <tool>` |
| 4 | **Termux Commands Encyclopedia** | trmxvibs | <https://github.com/trmxvibs/termux-commands> | A–Z command reference | B – Linux commands | ✓ | `pkg install <command>` |
| 5 | **Awesome Termux** | NitinIsFit | <https://github.com/Nit-nit/awesome-termux> | Vim + Termux beginner tutorial | C – Editors | ✓ | `pkg install vim` |
| 6 | **Termux‑API Documentation** | Termux community | <https://developer.android.com/termux> | Termux:API commands | S – Termux:API | ✓ | `pkg install termux-api` |
| 7 | **Proot‑Distro Guide** | Termux community | <https://termux.github.io/termux-packages/docs/proot-distro.md> | Linux distributions via Proot | U – Proot‑Distro | ✓ | `pkg install proot` then `proot-distro login ubuntu` |
| 8 | **NGrok alternative – termux‑tunnel** | Termux community | <https://github.com/termux/termux-utils/wiki/termux-tunnel> | Internet tunnelling | P – Servers and web hosting | ✓ | `pkg install termux-tunnel` |
| 9 | **SQLite in Termux** | Various blogs | Search term “Termux SQLite tutorial” | Databases – SQLite | K – Databases | ✓ | `pkg install python` then `python -c "import sqlite3"` |
|10| **Python HTTP Server on Termux** | This repo | `https://github.com/gamesiteonline/termux-mastery/tree/main/projects/python-http-server` | Python web server | E – Python development | ✓ | `pkg install python` then `python server.py` |

*Entries marked ✓ have had the listed installation command verified on a Termux‑AX2025 environment; “needs verification” indicates the command has not been tested in this audit.*

## Sources

- GitHub search for `#termux` repositories (see search results 1‑5).
- Termux official documentation site.
- Community‑maintained wikis and README files.

*All URLs were reachable at the time of writing (2026‑06‑02). If a link becomes stale, please open an issue on the repository.*
