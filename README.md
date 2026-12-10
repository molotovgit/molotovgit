<img src="assets/forest.svg" width="100%" alt="pen sketch of a pine forest at night, a cabin with one lit window">

I build agents that do real work on real machines, and the native code underneath them. Most of my work lives in private repos; this is the public part.

### agents

**[minipekka-hermes-setup](https://github.com/molotovgit/minipekka-hermes-setup)**<br>
The agent I talk to over Telegram. It runs commands on a Mac and a Windows PC over SSH, keeps memory and skills between sessions, and hands coding jobs to Claude. This repo is the setup with all secrets stripped out.

**[allowgram/.agents](https://github.com/molotovgit/allowgram/tree/main/.agents/skills)**<br>
The pipeline that builds allowgram. An agent picks up a task, implements it, builds and tests in a loop, reviews the result, then publishes. It has retry rules, recovers from stuck build locks and tests the UI by actually clicking through it.

**[multiplex, companion branch](https://github.com/molotovgit/multiplex/tree/feat/omarchy-companion)**<br>
When a coding agent on my laptop asks for permission, the request goes to my phone and I approve it there. It also keeps Claude, Codex and Gemini memory in sync across machines through git. Still on a branch.

**[windows-cluster-controller](https://github.com/molotovgit/windows-cluster-controller)**<br>
Sets up a 30-node Hyper-V cluster from one command. Each change had to get a JSON verdict from an LLM reviewer before it was merged.

### systems

**[CnC-Generals-ZeroHour-Android](https://github.com/molotovgit/CnC-Generals-ZeroHour-Android)**<br>
Generals: Zero Hour running natively on an arm64 phone. The game's Direct3D 8 calls go through DXVK to Vulkan on a Mali GPU, plus touch controls and a long list of rendering and audio fixes.

**[multiplex](https://github.com/molotovgit/multiplex)**<br>
SSH, SFTP and port forwarding for phone and desktop. Rust core, Flutter UI.

<img src="https://raw.githubusercontent.com/molotovgit/multiplex/main/docs/screenshots/overview.png" width="100%" alt="multiplex: hosts, terminal, snippets and keychain screens">

**[allowgram](https://github.com/molotovgit/allowgram)**<br>
A Telegram Desktop fork that only shows the chats on an allow-list and refuses requests it doesn't recognise.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/molotovgit/molotovgit/output/snake-forest.svg">
  <img src="https://raw.githubusercontent.com/molotovgit/molotovgit/output/snake.svg" width="100%" alt="snake eating the contribution graph">
</picture>
