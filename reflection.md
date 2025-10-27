1. Which issues were the easiest to fix, and which were the hardest? Why? 

Easiest to fix: 

Naming conventions and missing docstrings were the easiest. 
 Renaming functions like addItem → add_item and adding short, descriptive docstrings resolved multiple Pylint warnings quickly. 

File encoding warnings (W1514) and missing with statements were also simple one-line fixes by using with open(..., encoding="utf-8"). 

Hardest to fix: 

Global variable usage (stock_data) was the most challenging. 
 It required refactoring function signatures, adjusting all internal calls, and redesigning the data flow to pass stock_data as a parameter instead of using a global. 
 This was a design-level fix, not just a syntax correction. 

2. Did the static analysis tools report any false positives? If so, describe one example. 

Yes — one mild false positive came from Bandit’s “Use of eval” warning (B307). 
 In the original code, the eval() line was commented out and never executed, but Bandit still flagged it as a potential vulnerability. 
 While it was correct in principle (since eval is unsafe), in this context it wasn’t an active security risk — more of a theoretical one. 

3. How would you integrate static analysis tools into your actual software development workflow? 

Local Pre-commit Hooks: 
 Configure pylint, flake8, and bandit to run automatically before each commit using a tool like pre-commit. 
 This ensures basic linting and security checks are enforced early. 

Continuous Integration (CI): 
 Integrate the tools in a CI pipeline (GitHub Actions, GitLab CI, etc.). 

The build should fail if critical issues are detected. 

Developer IDE Setup: 
 Enable live linting in IDEs (VSCode, PyCharm) so that developers see issues as they type. 

This combination ensures consistent code quality checks across all stages — from local development to deployment. 

4. What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes? 

Code Quality & Readability: 

Code now follows PEP8 naming conventions and has clear type hints and docstrings, improving maintainability. 

Each function now has explicit parameters and return types, making the API predictable and self-documenting. 

Robustness & Safety: 

Removed unsafe functions (eval) and replaced risky patterns (bare except, global state). 

Added proper error handling (FileNotFoundError, TypeError, ValueError) for reliability. 

Using context managers (with open(...)) prevents file handle leaks. 

Maintainability & Reusability: 

Functions are pure — they don’t depend on external state. 

The codebase is now test-friendly, easily extensible, and ready for automation in CI/CD. 

 