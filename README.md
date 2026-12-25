<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/factory-dark.svg">
  <img src="images/factory-light.svg" width="100%" alt="Factory systems: runnable patterns behind the AI tools I built for a manufacturer">
</picture>

**[Open the live site](https://mohammed-ghanim-siddiqui.github.io/factory-systems/)** and try it: cut a sheet of glass, break a factory gate's network, or run a message sender that refuses to send twice.

<a href="https://mohammed-ghanim-siddiqui.github.io/factory-systems/"><picture><source media="(prefers-color-scheme: dark)" srcset="images/demo-dark.gif"><img src="images/demo.gif" width="100%" alt="The live demos: glass sheets being cut, gate entries surviving a lost network, and 60 messages sent without a repeat"></picture></a>

I am the only engineer on a glass and solar manufacturer's AI and automation work. Their code and data are private. This repository holds **fresh, simplified versions of the ideas that mattered most**, written with AI coding agents, on made-up data, with tests.

[![Tests](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/factory-systems/actions/workflows/tests.yml/badge.svg)](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/factory-systems/actions/workflows/tests.yml)

## The code

| Folder | The problem | The idea |
| --- | --- | --- |
| [`glass-cut-planner`](glass-cut-planner) | Glass snaps edge to edge, so most packing layouts cannot be cut | Guillotine cutting that compares which sheet sizes to stock |
| [`gate-ledger`](gate-ledger) | A guard's phone loses signal in the middle of a shift change | An append-only log and request IDs, so a resend is harmless |
| [`sender-guard`](sender-guard) | A timeout does not tell you if the message went out | Reserve each person first, and never retry an unclear send |
| [`order-intake`](order-intake) | An AI reader can invent a number on an order | Check every value against the words it came from |
| [`safe-publish`](safe-publish) | A half-finished update breaks a live page | Seal, check, switch in one step, and roll back on any mismatch |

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

Read the [case studies](CASE-STUDIES.md) for what I built, how each one stays safe, and what I would still improve.

## What this is not

This is not the client's code, and the numbers in the demos are invented. The figures in the case studies come from my own project reports. The Claude reader in `order-intake` is tested with a stand-in, not with live calls.
