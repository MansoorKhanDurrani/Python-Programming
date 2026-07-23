#  Python Practice — Foundations Series

A structured collection of Python exercises covering core language fundamentals through to file handling, completed as part of ongoing internship/coursework preparation. Each exercise is developed on its own feature branch and merged into `dev` via pull request, following a strict Git branching workflow.

---

##  Topics Covered

| # | Topic | Description |
|---|-------|-------------|

| 01 | **Basics — Variables & Types** | Variable creation, f-strings, and Python's core data types (`int`, `float`, `str`, `bool`, `NoneType`) |

| 02 | **Data Structures** | Lists, dictionaries, sets, and choosing the right container for a given problem |

| 03 | **Control Flow & Loops** | `for` loops, conditionals, and list comprehensions |

| 04 | **Functions** | Function definitions, default parameters, and manual algorithm implementation |

| 05 | **Iterators** | Manual iteration using `iter()` and `next()`, and the `StopIteration` exception |

| 06 | **Generators** | `yield`-based generators, infinite generators, and generator expressions vs. list comprehensions |

| 07 | **Decorators** | Higher-order functions, wrapping behavior with `@decorator` syntax, and a practical timer decorator |

| 08 | **Working with Files (CSV)** | Reading CSV data with `csv.reader` and `csv.DictReader`, basic data aggregation, and a `pandas` comparison |

---

##  Tasks Implemented

- **01 — Variables & Types**: Created warm-up variables with an f-string summary; predicted and verified data types with `type()`.
  
- **02 — Data Structures**: Performed list operations (append, insert, indexing); built a word-frequency counter with a dictionary; removed duplicates using a `set`; reasoned through container choice (`tuple`/`dict`/`set`/`list`) for four real-world scenarios.
  
- **03 — Control Flow & Loops**: Implemented FizzBuzz (1–20); summed even numbers 1–100 with both a loop and a one-line comprehension; filtered and transformed a word list using a single-line comprehension.
  
- **04 — Functions**: Implemented `is_even()`, `greet()` with a default parameter, and `my_max()` without relying on the built-in `max()`.
  
- **05 — Iterators**: Manually walked a list using `iter()`/`next()`; rebuilt `for`-loop behavior with a `while` loop and `StopIteration` handling.
  
- **06 — Generators**: Built a `countdown()` generator, an infinite `evens()` generator (limited with a counter and `break`), and compared a list comprehension against a generator expression.
  
- **07 — Decorators**: Wrote `run_twice()` to demonstrate functions as values; built an `announce` decorator and a `timer` decorator; explained the behavior of a `shout` decorator example.
  
- **08 — Working with CSV Files**: Read `sample_data.csv` with `csv.reader` and `csv.DictReader`; calculated the number of Engineers and the average age; compared the same task using `pandas`.

---

##  Blockers Faced & How They Were Resolved

| Blocker | Resolution |
|---|---|

| **Files saved with incorrect names/extensions** (e.g. a code comment line like `# -- coding utf-8 --` was picked up as the file name, saved as `.txt` instead of `.py`) | Switched from pasting content first in Notepad to creating the file with an explicit name first (`New-Item -ItemType File -Name "filename.py"` in PowerShell, or creating the file directly in VS Code) before adding any content. This ensured the file name was locked in before saving. |

| **`git add <file>` failing with "pathspec did not match any files"** | Root cause was usually being in the wrong directory or the file not actually existing yet under that name. Resolved by running `pwd`/`dir` to confirm the working directory and file presence before staging. |

| **Duplicate/typo Git ref error** (`cannot lock ref 'refs/heads/feature'`) when pushing a properly named feature branch | A branch had accidentally been created with the wrong name (missing part of the intended path). Resolved by deleting the incorrect branch both locally and remotely (`git branch -d` / `git push origin --delete`) before pushing the correctly named branch. |

| **GitHub reporting "there isn't anything to compare" between `dev` and a feature branch** | The feature branch had been created but no new commits were added on it yet. Resolved by verifying with `git log dev..feature/branch-name`, then committing the actual code changes to the feature branch before opening the PR. |

| **Direct commits accidentally made to `dev`** (e.g. README added directly instead of via a feature branch + PR) | Identified as a deviation from the required workflow. Going forward, all changes — including documentation — are made on a dedicated feature branch and merged into `dev` only through a reviewed pull request. |

---

##  Git Workflow

This repository follows a strict branching model:

- **`main`** — stable, fully verified code only (updated by merging `dev` once a set of exercises is complete)
  
- **`dev`** — integration branch where all completed feature work is merged
  
- **`feature/<number>-<description>`** — one branch per exercise (e.g. `feature/08-working-with-csv`), merged into `dev` via a reviewed pull request

**Rules enforced throughout this project:**

- No direct pushes to `main` or `dev`

- Every feature branch has its own pull request into `dev`
  
- PR descriptions are kept concise, using clear headings (Summary / Changes / Why)

---
