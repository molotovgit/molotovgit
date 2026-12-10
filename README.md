<img src="assets/banner.jpg" width="100%" alt="molotovgit: a forest disappearing into morning fog">

I build agents that do real work on real machines, and the native code underneath them. Most of it is private; this is the public part.

**Agents**
- **[minipekka-hermes-setup](https://github.com/molotovgit/minipekka-hermes-setup)**: an always-on agent I talk to over Telegram. It runs commands on my Mac and Windows machines over SSH and hands coding jobs to Claude.
- **[allowgram/.agents](https://github.com/molotovgit/allowgram/tree/main/.agents/skills)**: the agent pipeline that builds allowgram. It takes a task, implements it, tests it in a loop, reviews it and publishes it.
- **[multiplex (companion)](https://github.com/molotovgit/multiplex/tree/feat/omarchy-companion)**: approve coding agents' permission requests from your phone; syncs agent memory across machines.

**Systems**
- **[CnC-Generals-ZeroHour-Android](https://github.com/molotovgit/CnC-Generals-ZeroHour-Android)**: Generals: Zero Hour running natively on Android, with D3D8 translated to Vulkan through DXVK.
- **[multiplex](https://github.com/molotovgit/multiplex)**: an SSH, SFTP and port-forwarding client with a Rust core and a Flutter UI.
- **[allowgram](https://github.com/molotovgit/allowgram)**: a Telegram Desktop fork limited to an allow-list of chats.
- **[windows-cluster-controller](https://github.com/molotovgit/windows-cluster-controller)**: a 30-node Hyper-V cluster provisioned from one command.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity-dark.svg">
  <img src="assets/activity-light.svg" width="100%" alt="contributions per week over the last year, and languages used in public repos">
</picture>

<sub>Header photo: <a href="https://commons.wikimedia.org/wiki/File:Bohemia_-_Morning_fog_(52392410261).jpg">Morning fog</a> by Ted Moravec, CC0.</sub>
