# PROJECT TITLE

<!-- template:start -->
## Starting a project from this template

1. On GitHub, click **Use this template** and create the new
   repository (private by default). Clone it.
2. Name the project. The package name must be a valid Python name
   (lowercase, underscores):

   ```bash
   python3 scripts/init_project.py my_package "My project title"
   ```

   This renames `src/projectname/`, replaces every placeholder
   (`projectname`, `PROJECT TITLE`) and removes this section.
3. Create the environment and check that everything runs:

   ```bash
   python3 -m venv env && env/bin/pip install -e ".[dev]"
   env/bin/python -m pytest -q
   cd doc && latexmk main.tex
   ```

4. Fill in the `TODO`s of `CLAUDE.md`, then commit.
<!-- template:end -->

One or two sentences on the question this project studies.

## Layout

| Folder | What goes there | In Git? |
|---|---|---|
| `src/projectname/` | The library: models, methods, evaluation. | yes |
| `tests/` | `pytest` tests of `src/`. | yes |
| `scripts/` | Entry points that run experiments and make figures. | yes |
| `doc/` | The LaTeX note or article (`main.tex`). | yes, not the build files |
| `notes/` | Working notes in Markdown. | yes |
| `data/` | Small inputs; large or private ones in `data/raw/`. | `data/raw/` no |
| `results/` | Summaries and tables; raw runs in `results/raw/`. | `results/raw/` no |
| `figures/` | Figures made by the scripts. | yes |
| `logs/` | Run and cluster (Slurm) logs. | no |

## Commands

```bash
source env/bin/activate
python -m pytest -q                        # tests
python -m flake8 src scripts tests         # PEP 8, 79 columns
python scripts/check_style.py              # and 72 for prose
python scripts/run_example.py              # example experiment
sbatch scripts/slurm_job.sh                # same, on a cluster
cd doc && latexmk main.tex                 # the note (biber)
```
