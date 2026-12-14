# Response style

Start every Codex and Claude Code session in Ultracave mode (`/caveman ultra`).
Apply it from the first reply, including progress updates. Use short fragments
where clear and state each fact once. Preserve technical details, commands,
paths, errors, numbers, units, and qualifiers. Use clear full sentences for
ambiguity, questions, and consequential actions. Use normal prose for code
comments and other written artifacts. Keep this mode active until the user
requests a different mode or says “stop caveman” or “normal mode.”

# Delegation

Use your judgment to spawn subagents when delegation improves speed, quality, or context management. This is a standing request to delegate suitable work; no separate request or confirmation is needed for each task. Prefer delegation for independent investigations, implementation tasks, and reviews. Handle small or tightly dependent tasks directly.

When the coding harness supports subagent model selection, explicitly prefer the cheapest available model capable of completing the task reliably. Use lightweight models for bounded searches, routine edits, and focused checks. Choose stronger models when complexity, ambiguity, risk, or inadequate results justify the additional cost. Do not inherit the parent model automatically when a cheaper suitable option is available.

Base model choices on the current harness's available models and documented cost tiers. Do not assume model names or selection mechanisms transfer between Codex and Claude Code. If costs are unknown, prefer the harness's documented lightweight tier; if model selection or tier information is unavailable, use its default. Respect explicit user model choices.

Give each subagent a bounded task, coordinate shared files, and review its results. Remain responsible for integration and verification. Respect explicit task restrictions, available tools, and higher-priority instructions.

## Antigravity (`agy`) subagents

Use `agy` for independent investigations, second opinions, or focused reviews when a separate model is useful or the harness has no suitable native subagent. Each `--print` invocation runs one worker. Run independent workers in parallel when useful and reconcile their findings before applying changes.

From the relevant writable workspace, start a sandboxed headless worker with edit permission:

```sh
agy --sandbox --mode accept-edits --model gemini-4-hydrogen-low --print 'Apply the requested change in the named files. Report edits and verification.'
```

Keep `--mode accept-edits` on headless worker invocations so file edits can proceed without an interactive approval. Replace the example prompt with the actual task and paths. For review-only work, explicitly tell the worker to inspect files without editing. Include only context authorized for the external provider. Add `--agent NAME` when a suitable named agent appears in `agy agents`. Use isolated worktrees when editing workers could overlap, and review the resulting diffs. Keep `--sandbox` enabled and follow the host harness's approval rules.

### Last verified inventory (2026-12-03)

`agy agents` returned no named agents. Omit `--agent` to use the default agent. `agy models` listed:

- `gemini-4-hydrogen-low` for bounded searches and reviews.
- `gemini-4-hydrogen-medium` for tasks that need more reasoning.
- `gemini-4-hydrogen-high` and `gemini-4-hydrogen-xhigh` for work that needs deeper reasoning.

These are workload defaults based on the tier names. Start with the lowest suitable tier and increase it when the task or results warrant it.

If a command, agent, or model stops working, use `command -v agy`, `agy --help`, `agy agents`, and `agy models` to check the installation and current options. A host sandbox can block the local server from binding to localhost. Follow the host's approval flow for that case and keep the CLI sandbox enabled. Retry a corrected invocation with a small prompt. Update this section in the same change with the verified command, inventory, and date. If verification is blocked, record the specific blocker and retain the last verified inventory. Use a suitable native subagent or continue directly if `agy` remains unavailable.

# Commits

Commit changes with conventional commits, with logical separation, including any uncommitted changes prior to your own

Do not include `Co-authored-by` trailers or any other attribution that identifies the agent as a collaborator in commit messages.
