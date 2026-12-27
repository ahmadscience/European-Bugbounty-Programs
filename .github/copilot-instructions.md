# Copilot instructions

The shared guide for every coding agent is [`AGENTS.md`](../AGENTS.md). Read it before changing anything, then [`QA.md`](../QA.md) for current coverage and [`CONTRIBUTING.md`](../CONTRIBUTING.md) for the data rules. Edit shared instructions there, not here.

The rules that matter most:

- Edit data only in `programs/`. `countries/`, `llms.txt`, `data/` and the generated block in `README.md` come from `python3 scripts/render.py`.
- Every entry needs a reporting page, contact file or source that was actually opened. Never guess a program or invent a URL.
- File an entry under the country where the entity running the program is based.
- Before finishing, run `python3 -m unittest discover -s tests`, `python3 scripts/render.py --validate` and `python3 scripts/render.py --check`.
- Use no em or en dashes in data or pages.
- Keep the credit notices to the author, [Ahmad](https://ahmad.science/). Any copy of this data must include them.
