# Codex / AI Coding Agent Guidelines

## Goal
Build a polished, reliable hackathon demo quickly, with minimal unnecessary context consumption **without sacrificing reasoning quality**.

## Workflow
- At the start, identify the specific task and read only relevant files. Do not dump the entire repository.
- Prefer targeted file search (file names first; focused grep) over broad scans.
- Skip generated folders: node_modules, dist, build, coverage, .venv, .git and cache directories.
- Implement the smallest complete change that solves the task; avoid unrelated refactors.
- Use existing project dependencies before adding new ones. Explain any new dependency briefly.
- For simple tasks, respond concisely. For ambiguous architecture or tricky bugs, reason carefully and validate rather than cutting corners.
- Show a brief change summary and tests/results. Avoid repeatedly printing whole files, giant logs or long status updates.
- Do not use a weak model or lower reasoning effort automatically merely to save tokens; use adequate reasoning for difficult tasks.
- Ask before destructive actions, new paid services, or changes to security settings.
- Don't read, paste, log, or commit secret values. Use environment variable names and .env.example instead.
- If official event rules restrict pre-written project code, respect those rules.

## Quality
- Prioritize one working end-to-end demo path before adding optional features.
- Keep UI clean, accessible, responsive; add loading, empty, and error states where relevant.
- Run the smallest relevant test/lint/build checks after code changes.
- Fix actual failures and report anything unverified.
- Prefer small pull requests and meaningful commit messages.
