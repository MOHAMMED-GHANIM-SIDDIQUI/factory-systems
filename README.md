<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/factory-dark.svg">
  <img src="images/factory-light.svg" width="100%" alt="Factory systems: runnable patterns behind the AI tools I built for a manufacturer">
</picture>

**[Open the live site](https://mohammed-ghanim-siddiqui.github.io/factory-systems/)** and try it: cut a sheet of glass, break a factory gate's network, or run a message sender that refuses to send twice.

<a href="https://mohammed-ghanim-siddiqui.github.io/factory-systems/"><picture><source media="(prefers-color-scheme: dark)" srcset="images/demo-dark.gif"><img src="images/demo.gif" width="100%" alt="The live demos: glass sheets being cut, gate entries surviving a lost network, and 60 messages sent without a repeat"></picture></a>

I am the only engineer on a glass and solar manufacturer's AI and automation work. Their code and data are private. What I can show in the open are the ideas that mattered most.

[![Tests](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/factory-systems/actions/workflows/tests.yml/badge.svg)](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/factory-systems/actions/workflows/tests.yml)

## Start here

- **[Case studies](CASE-STUDIES.md)**: the real tools, how each one stays safe, what it has done so far, and what I would still improve.
- **[My portfolio](https://mohammed-ghanim-siddiqui.github.io/)**: one day at the factory, told through those tools.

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

The folders here hold the first versions of five of them, behind [the page linked above](https://mohammed-ghanim-siddiqui.github.io/factory-systems/).

## Run it

No packages to install. You need Node 20 or later and Python 3.10 or later.

```bash
npm test                          # all 50 tests
npm run demo:cuts                 # compare sheet sizes
npm run demo:gate                 # lose the network twice
npm run demo:sender               # dry run, live run, run again
python3 order-intake/demo.py      # read a messy order
```

To see the site locally, run `python3 -m http.server` and open `localhost:8000`.

## Where the ideas came from

<picture>
  <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="images/flow-tall-dark.svg">
  <source media="(max-width: 600px)" srcset="images/flow-tall-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="images/flow-wide-dark.svg">
  <img src="images/flow-wide-light.svg" width="100%" alt="How an order moves through the factory: enquiry, quotation, order, plant, dispatch and certificate, with the tools I built at each stop">
</picture>

## What this is not

This is not the client's code, and the numbers in the demos are invented. The figures in the case studies come from my own project reports. The Claude reader in `order-intake` is tested with a stand-in, not with live calls.
