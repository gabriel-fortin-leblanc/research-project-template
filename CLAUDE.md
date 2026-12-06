# PROJECT TITLE

TODO: what the project studies, in three or four sentences: the
problem, the methods compared, the data, and where the write-up
lives (`doc/main.tex`, or an Overleaf project, see below).

## Environment

- Python virtual environment in `env/`: `source env/bin/activate`.
  Install with `pip install -e ".[dev]"`; dependencies are listed
  in `pyproject.toml`, nowhere else.
- TODO: solvers and licences needed (Gurobi, MOSEK, ...).
- Long runs: Alliance Canada clusters (Slurm), starting from
  `scripts/slurm_job.sh`. Slurm logs go to `logs/`, never to the
  repository root.

## Commands

```bash
python -m pytest -q                        # all tests
python -m flake8 src scripts tests
python scripts/check_style.py              # 79 code / 72 prose
python scripts/run_example.py              # TODO: real entry points
cd doc && latexmk main.tex                 # biber, glossaries
```

## Layout

- `src/projectname/`: the library. Library modules never read
  command-line arguments, set seeds globally or configure logging;
  scripts do.
- `scripts/`: one entry point per experiment or figure.
- `tests/`: `pytest`; every module of `src/` has a test file.
- `doc/`: `main.tex` with `preamble.tex` (packages, macros,
  acronyms) and `references.bib` (exported from Zotero).
- `notes/`: working notes in Markdown.
- `data/`, `results/`: small files are tracked; anything large or
  private goes in `data/raw/` or `results/raw/`, which are ignored.
- `figures/`: written by scripts, never edited by hand.
- `logs/`: ignored.

TODO: list the modules of `src/projectname/` and what each holds,
once they exist.

## Rules that are easy to break

- **Python style.** PEP 8 strictly: 79 columns for code AND 72 for
  docstrings and comments. flake8 alone does not catch the second;
  always also run `scripts/check_style.py`. Numpy docstrings.
- **LaTeX style.** One paragraph per physical line (Gabriel uses Vim
  with soft wrap). Own lines for `\begin`/`\end`, `\label`,
  `\section`, and the inner lines of `equation`, `split`, `table`,
  `tabular`. Use the preamble macros (`\E`, `\R`, `\T`, `\gls{...}`)
  and `\textcite`/`\parencite`, never a plain-text citation. Never
  use em dashes in generated text.
- **Reproducibility.** Every figure, table and number in `doc/`
  comes from a script in `scripts/`, with its seed and inputs
  recorded next to the output. Generated tables (`doc/tab_*.tex`)
  are never edited by hand.
- **Nothing at the root.** Outputs go to `results/`, `figures/` or
  `logs/`, never to the repository root.
- TODO: notation and conventions specific to this project.

## Overleaf (if the write-up lives there)

TODO: delete this section if `doc/` is the write-up. Otherwise
give the project URL and id. Clone it with
`git clone https://git.overleaf.com/<id> overleaf`; `overleaf/` is
ignored by Git. Gabriel stores the Overleaf token with a Git
credential helper: never ask for it, print it or commit it. Fetch
freely; pull or push only when `git -C overleaf status` is clean.

## Working with Gabriel

- He writes in English, which is not his first language: end each
  reply with one or two short sentences on what could be improved
  in his message.
- When unsure of something, look it up in the documentation rather
  than guessing, and say so if nothing useful is found.
- Commit or push only when asked.
