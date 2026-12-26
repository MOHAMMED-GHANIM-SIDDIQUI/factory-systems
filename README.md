<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/factory-dark.svg">
  <img src="images/factory-light.svg" width="100%" alt="Factory systems: runnable patterns behind the AI tools I built for a manufacturer">
</picture>

I am the only engineer on a glass and solar manufacturer's AI and automation work. Their code and data are private. What I can show in the open are the ideas that mattered most.

[![Tests](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/factory-systems/actions/workflows/tests.yml/badge.svg)](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/factory-systems/actions/workflows/tests.yml)

## Start here

- **[Case studies](CASE-STUDIES.md)**: the real tools, how each one stays safe, what it has done so far, and what I would still improve.
- **[My portfolio](https://mohammed-ghanim-siddiqui.github.io/)**: a pile of work, sorted, with five of the projects playable on the page.

## Each idea has its own project

These began in this repository and grew. Each one has a live page, tests and made-up data.

| Project | The problem | |
| --- | --- | --- |
| [Glass cut planner](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/glass-cut-planner) | Glass snaps edge to edge, so most packing layouts cannot be cut | [Try it](https://mohammed-ghanim-siddiqui.github.io/glass-cut-planner/) |
| [Gate ledger](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/gate-ledger) | A guard's phone loses signal in the middle of a shift change | [Try it](https://mohammed-ghanim-siddiqui.github.io/gate-ledger/) |
| [WhatsApp sender guard](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/whatsapp-sender-guard) | A timeout does not tell you if the message went out | [Try it](https://mohammed-ghanim-siddiqui.github.io/whatsapp-sender-guard/) |
| [Order intake AI](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/order-intake-ai) | An AI reader can invent a number on an order | [Try it](https://mohammed-ghanim-siddiqui.github.io/order-intake-ai/) |
| [Solar gap finder](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/solar-gap-finder) | A missing reading looks like a dead plant | [Try it](https://mohammed-ghanim-siddiqui.github.io/solar-gap-finder/) |
| [Resume evidence match](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/resume-evidence-match) | Keyword software cannot tell doing from listing | [Try it](https://mohammed-ghanim-siddiqui.github.io/resume-evidence-match/) |
| [Lead audit desk](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/lead-audit-desk) | Somewhere in 60,000 leads are people nobody called | [Try it](https://mohammed-ghanim-siddiqui.github.io/lead-audit-desk/) |
| [Safe publish](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/safe-publish) | A half-finished update breaks a live page | [Try it](https://mohammed-ghanim-siddiqui.github.io/safe-publish/) |

The folders here hold the first versions of five of them.

## Run it

No packages to install. You need Node 20 or later and Python 3.10 or later.

```bash
npm test                          # all 50 tests
npm run demo:cuts                 # compare sheet sizes
npm run demo:gate                 # lose the network twice
npm run demo:sender               # dry run, live run, run again
python3 order-intake/demo.py      # read a messy order
```


## What this is not

This is not the client's code, and the numbers in the demos are invented. The figures in the case studies come from my own project reports. The Claude reader in `order-intake` is tested with a stand-in, not with live calls.
