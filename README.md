## Agentic & systems engineer

I build LLM agents that operate real machines (tool use, MCP, human-in-the-loop approval) and the native software underneath them: Rust and Flutter apps, a C++ desktop client, and a Vulkan game port for Android. Most of my work is in private repos; these are the public ones.

### Start here

- **[CnC-Generals-ZeroHour-Android](https://github.com/molotovgit/CnC-Generals-ZeroHour-Android)**<!-- stars:CnC-Generals-ZeroHour-Android --> · ★ 17<!-- /stars --> · Generals: Zero Hour running natively on Android, D3D8 translated to Vulkan
- **[minipekka-hermes-setup](https://github.com/molotovgit/minipekka-hermes-setup)** · an always-on agent controlled over Telegram that operates Mac and Windows machines
- **[multiplex](https://github.com/molotovgit/multiplex)** · SSH, SFTP and port-forwarding client for phone and desktop

### Projects

| Project | What it does | Stack |
|---|---|---|
| **Agents & automation** | | |
| [minipekka-hermes-setup](https://github.com/molotovgit/minipekka-hermes-setup) | Telegram-controlled agent that runs tools over SSH on two machines, keeps memory and skills, and delegates coding to Claude | Python, Hermes Agent, Claude Code |
| [allowgram/.agents](https://github.com/molotovgit/allowgram/tree/main/.agents/skills) | Multi-phase agent pipeline that builds allowgram: task, implementation, build and test loop, review, release | Claude Code, Grok, agent skills |
| [multiplex · companion](https://github.com/molotovgit/multiplex/tree/feat/omarchy-companion) | Approve coding agents' permission requests from a phone; sync Claude, Codex and Gemini memory across machines | Python, Claude Code hooks |
| **Systems & native** | | |
| [CnC-Generals-ZeroHour-Android](https://github.com/molotovgit/CnC-Generals-ZeroHour-Android) | Native arm64 port of a 2003 Direct3D 8 RTS with touch controls and on-device rendering and audio fixes | C++, SDL3, DXVK, Vulkan, Android NDK |
| [multiplex](https://github.com/molotovgit/multiplex) | SSH, SFTP and port forwarding with an encrypted vault and signature-verified updates | Rust, Dart, Flutter |
| [allowgram](https://github.com/molotovgit/allowgram) | Telegram Desktop fork that only shows allow-listed chats and rejects unknown request types | C++, Qt, FastAPI, React |
| **Infrastructure** | | |
| [windows-cluster-controller](https://github.com/molotovgit/windows-cluster-controller) · [host](https://github.com/molotovgit/windows-cluster-host) | One-command provisioning of a 30-node Hyper-V and MeshCentral cluster, with LLM-reviewed changes | PowerShell, Pester, Hyper-V, MongoDB |

### Tech stack

| Area | |
|---|---|
| Languages | Python · TypeScript · JavaScript · Rust · C++ · Dart · PowerShell · Bash |
| AI & agents | Claude Code · MCP servers · OpenAI, Anthropic and Gemini APIs · Codex · Playwright automation |
| Apps & UI | Flutter · Qt · React · FastAPI |
| Graphics & native | Vulkan · DXVK · SDL3 · Android NDK · Skia |
| Infrastructure | Linux · Docker · systemd · GitHub Actions · Cloudflare · Hyper-V · PostgreSQL · Redis · MongoDB |
| Testing | pytest · Pester · cargo test · flutter test · Playwright |

### Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity-dark.svg">
  <img src="assets/activity-light.svg" width="100%" alt="contributions per week over the last year, and languages used in public repos">
</picture>

**Recently updated**
<!-- recent:start -->
- [multiplex](https://github.com/molotovgit/multiplex) · Dec 10, 2026
- [windows-cluster-host](https://github.com/molotovgit/windows-cluster-host) · Dec 10, 2026
- [windows-cluster-controller](https://github.com/molotovgit/windows-cluster-controller) · Dec 10, 2026
- [allowgram](https://github.com/molotovgit/allowgram) · Nov 23, 2026
- [CnC-Generals-ZeroHour-Android](https://github.com/molotovgit/CnC-Generals-ZeroHour-Android) · Jul 30, 2026
<!-- recent:end -->
