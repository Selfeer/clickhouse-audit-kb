# Agents

This repository is data plus one script. Read `.claude/skills/audit-kb/SKILL.md` before
searching, adding entries, or refreshing from GitHub.

- Edit `entries/*.md` only through `kb.py import` (`--update` to change an entry) or
  `kb.py set`, then run `kb.py build`. Never edit `INDEX.md`, `index.json` or
  `site/index.html` by hand.
- Run `python3 -m unittest discover -s tests` before pushing. It also fails when the
  generated files are stale.
- Do not add an entry for a finding the developer fixed or agreed with.
