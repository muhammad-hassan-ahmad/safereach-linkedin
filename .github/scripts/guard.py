#!/usr/bin/env python3
"""Repository guard: refuse code that hides itself or runs automatically.

Added after the 2026-11-22 incident, where obfuscated JavaScript was appended
after long runs of spaces (init, vite.config.js) and package.json ran it on
every build. The patterns below are the ones that attack used.

Run from the repository root:  python3 .github/scripts/guard.py
Exit code 0 = clean, 1 = something suspicious. It only reads files (as text)
and never prints their content, so a payload cannot end up in the CI log.
"""

import json
import os
import re
import subprocess
import sys

problems = []


def fail(message):
    problems.append(message)


def tracked_files():
    out = subprocess.check_output(["git", "ls-files", "-z"])
    return [p for p in out.decode("utf-8", "replace").split("\0") if p and os.path.isfile(p)]


def is_text(path):
    try:
        with open(path, "rb") as handle:
            return b"\0" not in handle.read(8192)
    except OSError:
        return False


def read_lines(path):
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        return handle.read().splitlines()


files = tracked_files()

LOCK_OR_GENERATED = re.compile(r"(composer\.lock|package-lock\.json|yarn\.lock|pnpm-lock\.yaml)$|^public/build/|\.svg$|\.min\.(js|css)$")
SOURCE = re.compile(r"\.(js|mjs|cjs|ts|tsx|jsx|php|json|ya?ml|kts|gradle|sh|bat|cmd|ps1|py|rb)$")
HIDDEN_AFTER_SPACES = re.compile(r"[ \t]{60,}\S")
MAX_LINE = 2000

# 1. Code hidden far to the right of a normal line, or absurdly long source lines.
for path in files:
    if LOCK_OR_GENERATED.search(path) or not is_text(path):
        continue
    for number, line in enumerate(read_lines(path), start=1):
        if HIDDEN_AFTER_SPACES.search(line):
            fail(f"{path}:{number}: code hidden after a long run of spaces/tabs")
            break
    if SOURCE.search(path) and not path.endswith(".blade.php"):
        for number, line in enumerate(read_lines(path), start=1):
            if len(line) > MAX_LINE:
                fail(f"{path}:{number}: line of {len(line)} characters (limit {MAX_LINE})")
                break

# 2. Files that must not exist: the dropper names used so far and auto-run editor tasks.
FORBIDDEN_NAMES = {"init", "service", ".vscode/tasks.json", "config.bat"}
for path in files:
    if path in FORBIDDEN_NAMES or path.endswith("/service") or path.endswith("/.vscode/tasks.json"):
        fail(f"{path}: file that is not allowed in this repository")

# 2b. Editor settings that run code when a folder is opened (2026-11-28: the
#     prototype repo shipped .vscode/settings.json with task.allowAutomaticTasks
#     on and a folderOpen task that ran a fake font file with node).
AUTO_RUN = re.compile(r"\"runOn\"\s*:\s*\"folderOpen\"|\"task\.allowAutomaticTasks\"\s*:\s*(true|\"on\")", re.I)
for path in files:
    if (path.startswith(".vscode/") or "/.vscode/" in path or path.endswith(".code-workspace")) and is_text(path):
        if AUTO_RUN.search("\n".join(read_lines(path))):
            fail(f"{path}: editor setting that runs code automatically when the folder is opened")

# 3. Secrets must never be tracked.
for path in files:
    name = os.path.basename(path)
    if re.match(r"\.env(\..+)?$", name) and name != ".env.example":
        fail(f"{path}: environment file must not be committed")
    if re.search(r"\.(pem|key|p12|pfx|keystore|jks)$", name) or name.startswith("id_rsa") or name.startswith("id_ed25519"):
        fail(f"{path}: key/certificate file must not be committed")

gitignore = read_lines(".gitignore") if os.path.exists(".gitignore") else []
if ".env" not in [line.strip() for line in gitignore]:
    fail(".gitignore: '.env' must be ignored")

# 4. A "font" or "image" that is really text is a disguised script.
BINARY_EXT = re.compile(r"\.(ttf|otf|woff2?|eot|png|jpe?g|gif|webp|ico|mp3|mp4|zip|jar)$", re.I)
for path in files:
    if BINARY_EXT.search(path) and is_text(path) and os.path.getsize(path) > 0:
        fail(f"{path}: has a binary file extension but contains plain text")

# 5. package.json: build tools only, no lifecycle hooks, no remote dependencies.
if os.path.exists("package.json"):
    package = json.load(open("package.json", encoding="utf-8"))
    safe_script = re.compile(r"^(vite|tailwindcss|eslint|prettier|vitest|tsc)(\s+[\w./=:@-]+)*$")
    hook = re.compile(r"^(pre|post)|^(install|prepare|prepublish\w*|prepack|postpack)$")
    for name, command in (package.get("scripts") or {}).items():
        if hook.search(name):
            fail(f"package.json: lifecycle script '{name}' is not allowed")
        if not safe_script.match(command.strip()):
            fail(f"package.json: script '{name}' must run a build tool directly (vite, tailwindcss, eslint, prettier, vitest, tsc)")
    for section in ("dependencies", "devDependencies", "optionalDependencies"):
        for dependency, source in (package.get(section) or {}).items():
            if re.match(r"(git|github:|gitlab:|bitbucket:|https?:|file:|link:)", source):
                fail(f"package.json: dependency '{dependency}' comes from a non-registry source")
if os.path.exists(".npmrc"):
    if "ignore-scripts=true" not in [line.strip() for line in read_lines(".npmrc")]:
        fail(".npmrc: 'ignore-scripts=true' must stay enabled")

# 6. composer.json scripts must not shell out to downloaders or interpreters.
if os.path.exists("composer.json"):
    composer = json.load(open("composer.json", encoding="utf-8"))
    risky = re.compile(r"\b(curl|wget|bash|node|powershell|eval|base64|nc|ncat)\b", re.I)
    for name, commands in (composer.get("scripts") or {}).items():
        for command in ([commands] if isinstance(commands, str) else commands):
            if isinstance(command, str) and risky.search(command):
                fail(f"composer.json: script '{name}' runs a risky command")

# 7. Android/Gradle builds must not spawn background processes.
for path in files:
    if path.endswith((".gradle", ".gradle.kts")) and is_text(path):
        text = "\n".join(read_lines(path))
        if re.search(r"ProcessBuilder|Runtime\.getRuntime|\.exec\(|\"node\"|\bnode\s+\w+|startApi", text):
            fail(f"{path}: build script starts an external process")

# 8. Workflows: no pull_request_target, no pipe-to-shell.
for path in files:
    if path.startswith(".github/workflows/") and path.endswith((".yml", ".yaml")):
        text = "\n".join(read_lines(path))
        if "pull_request_target" in text:
            fail(f"{path}: pull_request_target is not allowed")
        if re.search(r"(curl|wget)[^\n|]*\|\s*(ba)?sh", text):
            fail(f"{path}: downloads and pipes into a shell")

# 9. Loaders that fetch code hidden in a blockchain transaction and run it
#    (2026-12-03 attack: utils/session.py read a transaction's input from an
#    Ethereum API and ran it with node).
CHAIN_LOADER = re.compile(r"ethplorer\.io|publicnode\.com|eth_getTransaction(?:ByHash)|getAddress(?:Transactions)|api\.trongrid\.io|bscscan\.com/api|bsc-data(?:seed)", re.I)
for path in files:
    if SOURCE.search(path) and not LOCK_OR_GENERATED.search(path) and is_text(path):
        if CHAIN_LOADER.search("\n".join(read_lines(path))):
            fail(f"{path}: downloads code from a blockchain transaction")

if problems:
    print("Guard FAILED:")
    for problem in problems:
        print(f"  - {problem}")
    sys.exit(1)

print(f"Guard passed ({len(files)} tracked files checked).")
