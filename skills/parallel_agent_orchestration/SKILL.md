# Parallel Agent Orchestration (Orca method, Muse-native)

## When to use

- Use when a task splits into independent parts that can run at once: multi-source research, several files to write, batch checks, or 用户 asks to 多开/并行/联合部派活.
- Do not parallelize steps that depend on each other's output, share the same files, or need one coherent voice.

## Source (verified 2026-12-27)

- stablyai/orca (MIT): desktop/mobile app that runs a fleet of coding agents (Claude Code, Codex, Grok, etc.) on the user's own subscriptions, with parallel git worktrees, orchestration (coordinator splits work, workers run in own workspaces, results return), chat-or-terminal views, diff review, and bots in Slack/Linear/GitHub.
- Not installed: it is a GUI app needing 用户's own paid agent subscriptions and his computer; Muse already provides the same pattern natively via subagents. Method only.

## Muse-native equivalent （联合部模式）

- 用户 is boss; main agent coordinates. Named seats help 用户 delegate: 代码席 (code/debug), 资料席 (research/files), 视频席 (video editing). Add seats per task, keep names stable within a project.
- Coordinator splits the task into self-contained briefs: goal, inputs, constraints, exact deliverable, boundaries. Workers do not inherit the transcript, so every fact they need goes in the brief.
- Spawn independent workers in the same turn; dependent steps wait for the handoff. Each worker reports back; coordinator synthesizes, verifies, and presents one coherent result — never paste raw worker output as the answer.
- Isolation: parallel workers write to separate files/folders (or separate git worktrees for code) to avoid clobbering. Shared progress file `progress.md` for multi-stage work, updated per stage.
- Review gate: coordinator checks worker claims against evidence (files, test output, sources) before reporting done. A worker's "completed" is a claim, not proof.
- Cost control: parallelize for wall-clock and coverage, not by default. Three focused workers beat ten vague ones. Stop or redirect workers that drift instead of letting them burn budget.

## When Orca itself would matter

- If 用户 later pays for Claude Code/Codex and wants a visual fleet dashboard on his own computer, Orca (orca.dev) is the tool; install and subscription are his decision. Until then, 联合部 subagents cover it.
