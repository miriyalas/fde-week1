================================================================================
 FDE 60-DAY SPRINT — WEEK 1 (DAYS 1-7)
 Zero to Hero Setup + Day-by-Day Guide
================================================================================

This file explains, in plain steps:
  1. What tools you need on your computer, and what each one actually IS
  2. How to set everything up, once, from scratch
  3. What you will HAVE and be ABLE TO DO after each day
  4. The exact commands to run each day's code
  5. Fixes for the errors people usually hit on Windows

You do not need to know any of this already. Read top to bottom the first
time; after that, just jump to the day you're on.


================================================================================
 PART 1 — TOOLS YOU NEED (install these once)
================================================================================

--------------------------------------------------------------------------
1.1  VS Code  (your code editor)
--------------------------------------------------------------------------
WHAT IT IS:
  A free text editor made for writing code. You open your project folder
  in it, and it shows your files on the left, your code in the middle, and
  has a built-in terminal at the bottom.

INSTALL:
  Download from https://code.visualstudio.com and run the installer.
  Accept the defaults.

OPEN YOUR PROJECT:
  - Open VS Code
  - File > Open Folder
  - Pick your fde-week1 folder

OPEN A TERMINAL INSIDE VS CODE (this is what "VSC terminal" means):
  - Menu: Terminal > New Terminal
  - Or the shortcut: Ctrl + `  (the backtick key, top-left of your keyboard)
  - A PowerShell prompt opens at the bottom, already sitting inside your
    project folder. This is where you type every command in this guide.

--------------------------------------------------------------------------
1.2  Terminal / PowerShell  (how you "talk" to your computer)
--------------------------------------------------------------------------
WHAT IT IS:
  A text window where you type commands instead of clicking buttons.
  "PS C:\Users\you\...>" is PowerShell showing you where you currently are.
  Windows already has this built in — you don't need to install it. The
  VS Code terminal (above) IS a PowerShell window, just opened for you.

--------------------------------------------------------------------------
1.3  Python  (the language everything in Week 1 is written in)
--------------------------------------------------------------------------
WHAT IT IS:
  The programming language. Without it installed, commands like
  "python" or "pip" do nothing.

INSTALL:
  Download from https://python.org/downloads (Windows installer).
  IMPORTANT: on the first install screen, tick the box that says
  "Add python.exe to PATH" before clicking Install. This is the single
  most common thing people forget, and it's why "python" or "pip"
  sometimes "aren't recognized" in the terminal.

CHECK IT WORKED:
  python --version
  (If that fails, try:  py --version  — Windows sometimes only registers
  the "py" launcher instead of "python".)

--------------------------------------------------------------------------
1.4  pip  (installs other people's Python code for you)
--------------------------------------------------------------------------
WHAT IT IS:
  Python's package manager. When a project needs a library (like
  "streamlit" or "httpx"), pip downloads and installs it for you so your
  code can use it. It comes bundled with Python — nothing extra to install.

CHECK IT WORKED:
  pip --version

--------------------------------------------------------------------------
1.5  venv  (keeps each project's installed packages separate)
--------------------------------------------------------------------------
WHAT IT IS:
  A "virtual environment" — a private, isolated copy of Python just for
  one project. Without it, every project on your computer shares the same
  pile of installed packages, and they eventually conflict with each
  other (project A needs version 1 of something, project B needs version 2).
  venv is built into Python already — nothing extra to install.

HOW YOU USE IT (per project):
  python -m venv .venv              <- creates the private environment
  .venv\Scripts\activate            <- turns it "on" for this terminal
  (you'll see "(.venv)" appear at the start of your prompt once it's on)

--------------------------------------------------------------------------
1.6  uv  (a much faster alternative to pip + venv)
--------------------------------------------------------------------------
WHAT IT IS:
  A newer tool that does what pip and venv do, but a lot faster, and with
  one command instead of several. It is NOT required for Week 1 — the
  instructions below use plain pip/venv because they need zero extra
  installs. If you want to try uv later, this is what it replaces:

  Old way:                              The uv way:
    python -m venv .venv                  uv venv
    .venv\Scripts\activate                 (then just prefix commands
    pip install -r requirements.txt         with "uv run", e.g.)
                                           uv run streamlit run app.py

  INSTALL (optional, only if you want it):
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

--------------------------------------------------------------------------
1.7  Git  (saves your work's history, and pushes it to GitHub)
--------------------------------------------------------------------------
WHAT IT IS:
  A tool that tracks every change you make to your files over time, and
  lets you upload ("push") that history to GitHub so it's backed up and
  shareable.

INSTALL:
  Download from https://git-scm.com/download/win and run the installer
  (defaults are fine).

CHECK IT WORKED:
  git --version

--------------------------------------------------------------------------
1.8  Docker Desktop  (only needed for Day 6-7, PostgreSQL)
--------------------------------------------------------------------------
WHAT IT IS:
  Lets you run a full database server (PostgreSQL) on your computer
  without installing it directly — it runs inside an isolated "container"
  instead, and you can delete it cleanly when you're done.

INSTALL:
  Download from https://www.docker.com/products/docker-desktop
  After installing, open Docker Desktop once and leave it running in the
  background whenever you do Day 6-7 work.


================================================================================
 PART 2 — ONE-TIME PROJECT SETUP
================================================================================

Do this once, from the fde-week1 folder, in your VS Code terminal:

  cd C:\Users\vanis\miriyalaS\fde-week1
  python -m venv .venv
  .venv\Scripts\activate

You should now see "(.venv)" at the start of your prompt. From now on,
always activate it first ( .venv\Scripts\activate ) whenever you open a
new terminal to work on this project.

If PowerShell refuses to run the activate script with a security error,
run this once (as a normal user, not admin) and try again:
  Set-ExecutionPolicy -Scope CurrentUser RemoteSigned


================================================================================
 PART 3 — DAY BY DAY: WHAT YOU GET, AND HOW TO RUN IT
================================================================================

--------------------------------------------------------------------------
 DAY 1 — Python setup & basics
--------------------------------------------------------------------------
WHAT YOU'LL HAVE AFTER THIS DAY:
  - Proof your Python install works correctly
  - Hands-on practice with the 10 most-used pieces of core Python: data
    types, strings, lists, dicts, loops, functions, error handling, classes

RUN IT:
  cd day1_python_basics
  python hello.py
  python practice_snippets.py

WHAT "DONE" LOOKS LIKE:
  hello.py prints your Python version, OS, and whether a venv is active.
  practice_snippets.py prints 10 labelled sections of output, one per
  snippet, with no errors.

--------------------------------------------------------------------------
 DAY 2 — C# -> Python concepts
--------------------------------------------------------------------------
WHAT YOU'LL HAVE AFTER THIS DAY:
  - A mental map from C# to Python: functions, classes/OOP, modules
    (pip vs NuGet), and error handling (try/except vs try/catch)

RUN IT:
  Open day2_notes/csharp_to_python_notes.md in VS Code (or any text
  editor) and read it. There's no script to run — it's reference notes,
  written so the code snippets inside it can be pasted into a Python
  file and run if you want to try them yourself.

--------------------------------------------------------------------------
 DAY 3 — Practice: JSON <-> CSV utility
--------------------------------------------------------------------------
WHAT YOU'LL HAVE AFTER THIS DAY:
  - A real, working command-line tool that converts a JSON file of
    records into a CSV file, and back again

RUN IT:
  cd day3_csharp_to_python
  python json_csv_utility.py to-csv sample_tickets.json my_output.csv
  python json_csv_utility.py to-json my_output.csv back_to_json.json

WHAT "DONE" LOOKS LIKE:
  Each command prints "Wrote N row(s) to <file>". Open my_output.csv in
  Excel or VS Code to see the converted data.

--------------------------------------------------------------------------
 DAY 4 — Async + typed data
--------------------------------------------------------------------------
WHAT YOU'LL HAVE AFTER THIS DAY:
  - A script that fetches 3 web addresses AT THE SAME TIME instead of one
    after another, and proves it by timing itself
  - Each response validated with a Pydantic model (a tool that checks
    data is shaped correctly before you trust it)

SETUP (first time only):
  pip install httpx pydantic

RUN IT:
  cd day4_async
  python async_fetch.py

WHAT "DONE" LOOKS LIKE:
  Prints 3 results, then a line like:
    Total wall time: 2.06s (slowest single call: 2.01s)
  That's the proof — if it had run one-by-one, the total would be close
  to the SUM of all three, not just the slowest one.
  (Needs normal internet access to work.)

--------------------------------------------------------------------------
 DAY 5 — Weekend project: API -> CSV CLI
--------------------------------------------------------------------------
WHAT YOU'LL HAVE AFTER THIS DAY:
  - Your own command-line tool with proper flags (--out, --endpoint,
    --limit), the same style real CLI tools use

SETUP (first time only):
  pip install httpx

RUN IT:
  cd day5_cli_project
  python fetch_to_csv.py --out users.csv --limit 5
  python fetch_to_csv.py --out posts.csv --endpoint posts --limit 10

WHAT "DONE" LOOKS LIKE:
  Prints "Wrote N row(s) from /<endpoint> to <file>". Open the CSV to see
  real data pulled live from the internet.
  Full instructions also in day5_cli_project/README.md.

--------------------------------------------------------------------------
 DAY 6-7 — PostgreSQL: schema, joins, CRUD
--------------------------------------------------------------------------
WHAT YOU'LL HAVE AFTER THESE DAYS:
  - A real database running on your machine, with a "support tickets"
    schema (the same one reused in later weeks)
  - 20 practice SQL queries you've actually run against real data:
    SELECT/WHERE/GROUP BY/HAVING, then JOINs/UPDATE/DELETE/UPSERT

SETUP (first time only — needs Docker Desktop running):
  cd day6_7_postgres
  docker compose up -d

LOAD THE DATA (first time only):
  psql -h 127.0.0.1 -U fde -d fde_practice -f schema.sql
  psql -h 127.0.0.1 -U fde -d fde_practice -f seed_data.sql
  (password when asked: fde_sprint)

  If "psql" isn't recognized, install the PostgreSQL command-line tools
  from https://www.postgresql.org/download/windows/ (you only need the
  "Command Line Tools" component, not the full server — Docker is
  already running the server for you).

RUN THE PRACTICE QUERIES:
  psql -h 127.0.0.1 -U fde -d fde_practice -f day6_queries.sql
  psql -h 127.0.0.1 -U fde -d fde_practice -f day7_queries.sql

  Full explanation of every query in day6_7_postgres/README.md.

--------------------------------------------------------------------------
 BONUS — One Streamlit app over everything above
--------------------------------------------------------------------------
WHAT IT IS:
  A single web page (running on your own machine) with one tab per day,
  so you can click buttons instead of typing commands — it calls the
  exact same code from Days 1-7 underneath.

SETUP (first time only):
  cd streamlit_app
  pip install -r requirements.txt

RUN IT:
  streamlit run app.py

  If you get "streamlit is not recognized", use this instead:
  python -m streamlit run app.py

  It opens automatically in your browser at http://localhost:8501


================================================================================
 PART 4 — COMMON ERRORS AND FIXES
================================================================================

"python is not recognized..."
  -> Python wasn't added to PATH during install. Reinstall Python and
     tick "Add python.exe to PATH" on the first screen. Or just use "py"
     instead of "python" everywhere.

"streamlit is not recognized..."
  -> It installed, but Windows can't find it on PATH. Use:
     python -m streamlit run app.py

"Could not open requirements file: No such file or directory"
  -> You're in the wrong folder. requirements.txt only exists inside
     streamlit_app/. Run "cd streamlit_app" first.

"remote: Repository not found" (when doing git push)
  -> The repo doesn't exist on GitHub yet. Create it first at
     https://github.com/new with the exact name you're pushing to, THEN
     push.

"running scripts is disabled on this system" (when activating venv)
  -> Run this once:  Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
     then try  .venv\Scripts\activate  again.


================================================================================
 WHAT'S NEXT
================================================================================
Week 2 moves on to FastAPI and building a real "Ticket API" (Days 8-14) —
the same support-tickets schema from Day 6-7 gets wired up to an actual
web API, which is where this sprint starts looking like real backend
engineering work.
================================================================================