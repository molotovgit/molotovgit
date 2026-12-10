### Agentic & systems engineer

I build LLM agents that do real work on real machines, and the systems underneath them: tool-using agents over Telegram, multi-phase agent development pipelines with review loops, human-in-the-loop approval on the phone, and native code down to the Vulkan layer.

**Open to remote roles** in agentic / AI-platform engineering.

#### Agents & LLM automation

- **[minipekka-hermes-setup](https://github.com/molotovgit/minipekka-hermes-setup)**: reproducible, secrets-free setup for an always-on agent. One "brain" reachable over Telegram runs commands across a Mac and a Windows PC over SSH, keeps persistent memory and skills, and delegates code-writing to Claude.
- **[allowgram: agent pipeline](https://github.com/molotovgit/allowgram/tree/main/.agents/skills)**: the multi-phase agent workflow used to build allowgram itself: inbox → perform-task → build and test loop → review → publish. Includes retry rules, build-lock recovery and computer-use UI testing, with adapters for Claude and Grok.
- **[multiplex: companion (in progress)](https://github.com/molotovgit/multiplex/tree/feat/omarchy-companion)**: relays coding agents' permission requests to the phone for approval, syncs Claude, Codex and Gemini memory across machines through git, and has an end-to-end test against a real Claude Code session.
- **[windows-cluster-controller](https://github.com/molotovgit/windows-cluster-controller)**: every change reviewed by an LLM reviewer subagent that returns a structured JSON verdict before merge.

#### Systems

- **[CnC-Generals-ZeroHour-Android](https://github.com/molotovgit/CnC-Generals-ZeroHour-Android)**: native arm64 port of a 2003 D3D8 RTS. SDL3 + DXVK (D3D8 → Vulkan) on Mali GPUs, touch controls, on-device rendering and audio fixes.
- **[multiplex](https://github.com/molotovgit/multiplex)**: SSH, SFTP and port-forwarding client for phone and desktop. Rust core, Flutter UI, encrypted vault, signature-verified self-updates.
- **[allowgram](https://github.com/molotovgit/allowgram)**: Telegram Desktop fork that enforces conversation allow-lists and fails closed on unknown request types (C++/Qt, signed Windows releases).
- **[windows-cluster-controller](https://github.com/molotovgit/windows-cluster-controller)** / **[host](https://github.com/molotovgit/windows-cluster-host)**: one-command provisioning of a 30-node Hyper-V + MeshCentral Windows cluster, in idempotent PowerShell stages with Pester tests.

**Stack:** Python · TypeScript / Node · Rust · C++ · Dart / Flutter · PowerShell · Docker · Linux · Claude Code · MCP

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/molotovgit/molotovgit/output/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/molotovgit/molotovgit/output/snake.svg">
  <img alt="snake eating my contribution graph" src="https://raw.githubusercontent.com/molotovgit/molotovgit/output/snake.svg">
</picture>
