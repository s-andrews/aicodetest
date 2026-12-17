# Coding with AI — Teaching Guide

*A one-day course on fundamentals of agentic software development.*

---

## Course Overview

| Item | Detail |
|---|---|
| **Duration** | 1 day (~6 hours of content + breaks) |
| **Prerequisites** | Basic programming literacy (any language) |
| **Environment** | Pre-configured terminal with Python venv, git, and this repository |
| **Outcome** | Students can confidently use an agentic coding AI as a productive pair programmer while maintaining professional code-quality standards |

---

## Learning Objectives

By the end of the day students will be able to:

1. Understand what an AI coding agent is and how it differs from a chatbot or copilot.
2. Write effective prompts and instructions that produce reliable code.
3. Use a virtual environment to manage project dependencies.
4. Use git for version control alongside iterative AI-assisted development.
5. Debug, test, and verify code produced by an AI agent.
6. Structure a project and reason about its architecture before delegating implementation.
7. Recognise limitations, risks, and responsible use patterns.

---

## Schedule

| Time | Module | Mode |
|---|---|---|
| 09:00 – 09:45 | **1.** What is an Agentic Coding AI? | Talk + Demo |
| 09:45 – 10:45 | **2.** Prompting for Code | Guided Exercise |
| 10:45 – 11:00 | *Break* | |
| 11:00 – 12:00 | **3.** Virtual Environments & Dependencies | Guided Exercise |
| 12:00 – 13:00 | *Lunch* | |
| 13:00 – 14:00 | **4.** Git & Iterative Development with AI | Guided Exercise |
| 14:00 – 15:00 | **5.** Reading, Debugging & Testing AI Output | Guided Exercise |
| 15:00 – 15:15 | *Break* | |
| 15:15 – 16:15 | **6.** Architecture First — Planning Before Coding | Group Exercise |
| 16:15 – 16:30 | **7.** Responsible Use & Wrap-up | Discussion |

---

## Module 1 — What is an Agentic Coding AI?

**Goal:** Set expectations and demystify the tool.

### Key Concepts

- **Copilot vs. Agent** — A copilot completes lines or functions on demand. An agent takes a task description, reasons about it, plans steps, and executes them autonomously using tools (file edit, shell execution, search, etc.).
- **Tool use** — The agent doesn't just write text; it can run commands, read files, install packages, and iterate on its own output.
- **The human-in-the-loop loop** — The agent is a force multiplier, not an autopilot. The developer remains the architect, reviewer, and final authority.

### Discussion Points

- When is an agent helpful? When might it be dangerous?
- Analogy: the agent is a junior developer who reads everything you write, executes your suggestions, but has no context beyond what you give it.

### In-the-Box Demo

- Show the student their own environment — the venv, the repo, the git history.
- Run a simple command together to ask the agent to create a small script.
- Point out the agent's thought process and tool calls (visible in the chat).

---

## Module 2 — Prompting for Code

**Goal:** Learn to write clear, structured instructions.

### Key Concepts

| Principle | Explanation |
|---|---|
| **Be specific** | Vague prompts → vague code. Name inputs, outputs, file structure, and constraints. |
| **Give context** | Tell the agent what already exists (e.g., "There is already a `venv` in this repo"). |
| **Define success** | State how output will be tested or verified so the agent can self-check. |
| **Iterate, don't rewrite** | It's faster to guide an agent through small corrections than to start over. |

### Exercise — *Build a CLI Calculator*

Students use the agent to create a CLI calculator that:

1. Accepts two numbers and an operator (+, −, ×, ÷) from command-line arguments.
2. Prints the result and handles division by zero gracefully.
3. Includes a `--help` flag that explains usage.

**Guided prompt structure students should try:**

> "Create a file called `calculator.py` in the current directory. It should be a Python CLI tool that takes two numbers and an operator as command-line arguments and prints the result. Handle division by zero with a clear error message. Use `argparse` for the CLI interface."

After the first attempt:
- Run it, observe the output, ask the agent to fix any bugs.
- Add a second feature and repeat.

### Debrief

- What did the agent get right on the first try?
- Where did it go wrong and why?
- How did your prompt wording affect the quality of the output?

---

## Module 3 — Virtual Environments & Dependencies

**Goal:** Understand why dependency isolation matters and how to manage it with an agent.

### Key Concepts

- A **virtual environment** isolates packages per project — no global pollution, reproducible builds.
- `venv` creates a self-contained Python environment.
- `pip install` adds packages; `pip freeze` records them.
- **Agents can and should manage dependencies** — but the student must review what gets installed and why.

### Exercise — *Add a New Feature with a Dependency*

Continuing from Module 2, students add a feature that requires a third-party package (e.g. `requests` to fetch weather data from a free API).

1. Ask the agent to install the package into the existing venv.
2. Verify with `pip list` or `pip freeze`.
3. Use the package in the code.
4. Run and verify.

### Discussion

- Why use `venv/bin/python` instead of `python`?
- What happens when you share the repo — does the venv get shared? (No — teach `.gitignore` for `venv/`.)
- How do you audit what the agent installed?

---

## Module 4 — Git & Iterative Development with AI

**Goal:** Develop a disciplined workflow: commit often, commit small, use the agent as your pair programmer.

### Key Concepts

| Git Concept | How it fits with AI |
|---|---|
| **Commits** | Make a commit *before* asking the agent for a big change — it's an easy rollback point. |
| **Branches** | Use a branch for experiments; merge only when tests pass. |
| **`.gitignore`** | Exclude `venv/`, `__pycache__/`, `.env` files. |
| **Diff review** | Always read what changed before committing. |

### Workflow to Teach

```
1. git status           → See current state
2. git commit -am "feat: ..."  → Safe checkpoint
3. Ask agent for change
4. Run the code
5. If it breaks: git checkout .  → Undo, then guide differently
6. If it works:  git add . && git commit -am "feat: ..."
```

### Exercise — *Feature Branch Workflow*

Students:
1. Create a branch: `git checkout -b feature/calculator`
2. Use the agent to add a new feature (e.g. a `--version` flag or a loop mode).
3. Run the code, verify it works.
4. Commit with a meaningful message.
5. Switch back and merge: `git checkout main && git merge feature/calculator`

### Discussion

- Why commit *before* asking the agent?
- What makes a good commit message?
- When should you *not* commit?

---

## Module 5 — Reading, Debugging & Testing AI Output

**Goal:** Develop the critical skills of verifying AI-generated code.

### Key Concepts

- **You own the code.** If it runs, you understand it. If you can't read it, you can't maintain it.
- Agents make mistakes: wrong APIs, outdated libraries, incorrect logic, security oversights.
- **Debugging is the developer's job**, not the agent's.

### Skills to Practice

1. **Reading generated code** — Walk through a script line-by-line. Explain each part.
2. **Adding print statements / logging** — Ask the agent to add diagnostic output.
3. **Using the shell** — Run with invalid inputs, check error messages.
4. **Writing a test** — Ask the agent to write a simple test, then run it yourself.
5. **Asking the agent to fix** — After running tests, report the failure and ask for a fix.

### Exercise — *Break and Fix*

1. Use the agent to create a function with a subtle bug (e.g., off-by-one, incorrect condition).
2. Run it and observe the wrong output.
3. Ask the agent to find and fix the bug.
4. Critically review the fix — is it correct? Did it introduce a new issue?

### Discussion

- What patterns do AI agents tend to get wrong?
- How do you distinguish a good fix from a lucky fix?
- Why is reading the diff more important than reading the whole file?

---

## Module 6 — Architecture First: Planning Before Coding

**Goal:** Learn to think about design before asking an agent to write code.

### Key Concepts

- The biggest mistake students make: **asking the agent to "build me a web app"** without any plan.
- A good prompt starts with a **structure**, not just an idea.
- Pseudocode, file listings, and interface contracts are cheap — they save hours.

### The Planning Framework

```
1. What does this do?          → One-sentence purpose
2. What are the inputs/outputs? → CLI args, files, API calls
3. What files will it have?     → List each file and its role
4. What libraries does it use?  → Name them and why
5. How will you test it?       → Example commands, expected output
```

### Exercise — *Plan Then Build*

Students plan a small application (e.g., a script that reads a CSV file and produces a summary report) by filling in the five questions above, then use the agent to implement it.

**Expected file structure from the plan:**

```
reporter.py          — main entry point
    ├── read_csv()   — reads and validates input
    └── summarize()  — computes stats
```

Compare: students who plan first vs. those who dive straight in. The difference in quality and time is usually dramatic.

---

## Module 7 — Responsible Use & Wrap-up

**Goal:** Establish safe, ethical, and effective long-term practices.

### Key Principles

| Principle | What it means |
|---|---|
| **Security** | Never paste secrets, keys, or proprietary code into a public model. |
| **IP** | Check your organisation's policy on AI-generated code. |
| **Accuracy** | An agent's "fact" is a guess, not a citation. Verify externally. |
| **Dependence** | Don't let the agent become a crutch — your goal is to learn, not outsource. |
| **Bias & fairness** | AI can reproduce or amplify bias. Review generated content critically. |
| **Privacy** | Don't input personal data, health records, or customer information. |

### Resources

- **NCBI E-Utilities documentation** — https://www.ncbi.nlm.nih.gov/books/NBK25500/
- **Python documentation** — https://docs.python.org/3/
- **git documentation** — https://git-scm.com/doc
- **requests library** — https://requests.readthedocs.io/

### Final Challenge (Optional)

Students use the agent to extend the gene analyzer from the starter repo with one new feature of their choice, following the full workflow: plan → commit → implement → test → commit → merge.

---

## Appendix: Common Pitfalls & How to Address Them

| Pitfall | How to guide students |
|---|---|
| "The agent is magic, it'll figure it out." | Show a deliberately vague prompt and compare the bad output to a specific one. |
| Blindly accepting AI output | Practice reviewing diffs line-by-line; show a subtle bug the agent introduced. |
| Over-relying on the agent | Set a rule: "You must explain every line of code the agent writes before you commit." |
| Ignoring errors | Teach them to read the traceback, not just copy-paste it back to the agent. |
| Committing everything | Reinforce the "checkpoint before change" habit. |
| Forgetting the venv | Make `venv/bin/python` a muscle-memory habit — it's non-negotiable. |
