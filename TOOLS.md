# Developer Tool Exploration

## Tool 1: Ruff

### What problem does this tool solve?

Ruff is a Python linter and formatter that helps developers identify coding and formatting issues. It helps maintain consistency throughout a project without having to manually review every line of code.

### How did I use it?

I installed Ruff using `python -m pip install ruff`. I used `ruff check .` to identify coding issues and `ruff format --check .` to identify files that needed formatting.

### What did it find, change, or automate?

Ruff initially found one issue involving unorganized imports and two Python files that needed formatting. It also helped me identify three duplicate test functions after I added additional automated tests.

### What did I change in response?

I used `ruff check . --fix` to organize my imports and `ruff format .` to automatically format my code. I also manually removed the duplicate test functions and corrected an extra parameterization decorator.

### Before and After

| Measurement | Before | After |
|---|---:|---:|
| Linting violations | 1 | 0 |
| Files needing formatting | 2 | 0 |
| Properly formatted files | 3 | 5 |

My screenshot submitted to Blackboard demonstrates the initial improvements. I also verified that all Ruff checks passed after adding my additional tests.

### Would I use this tool again?

Yes, I would use Ruff again because it makes maintaining consistent code much easier. It also helped me identify duplicate functions that I probably wouldn't have noticed otherwise.

**Documentation:** https://docs.astral.sh/ruff/

---

## Tool 2: pytest-cov

### What problem does this tool solve?

Pytest-cov measures how much of a Python program is executed by automated tests. It helps developers identify areas of their code that aren't being tested, even when all their existing tests pass.

### How did I use it?

I installed pytest-cov using `python -m pip install pytest-cov`. I then ran `python -m pytest --cov=inventory_manager --cov-report=term-missing` to measure coverage and identify which lines weren't being tested.

### What did it find, change, or automate?

Although all 39 of my original tests passed, pytest-cov revealed that only 42% of my Inventory Manager code was covered. Most of the uncovered code involved user input, displaying information, and interacting with the main menu.

### What did I change in response?

I added 18 additional tests covering interactive functions such as adding, removing, updating, searching, and displaying inventory items. I used monkeypatch to simulate user input, capsys to verify printed output, and temporary files to avoid modifying my actual inventory.

### Before and After

| Measurement | Before | After |
|---|---:|---:|
| Test coverage | 42% | 97% |
| Passing tests | 39 | 57 |
| Covered statements | 73 | 169 |
| Uncovered statements | 101 | 5 |

My screenshot submitted to Blackboard shows both the original and improved coverage results. I also verified that the application still starts and exits correctly.

### Would I use this tool again?

Yes, because before using pytest-cov, I assumed that having 39 passing tests meant most of my program was being tested. It helped me realize how much of my application was actually being overlooked.

**Documentation:** https://pytest-cov.readthedocs.io/

---

## Overall Reflection

I believe pytest-cov provided the most value to my project because it helped me identify a major weakness in my existing automated tests. I was able to increase my coverage from 42% to 97% without changing the functionality of my application. Ruff was also useful because it improved the consistency of my code and helped identify mistakes while I was adding new tests. I could see myself using both tools in future projects considering how easy they were.