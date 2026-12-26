<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/factory-dark.svg">
  <img src="images/factory-light.svg" width="100%" alt="Factory Systems. Case studies and sample code from the Birkan project.">
</picture>

Case studies and sample code from my work as the only engineer on the Birkan Engineering project, for a glass and solar manufacturer. The company's own code and data are private, so the code here is a separate version with sample data.

[![Tests](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/factory-systems/actions/workflows/tests.yml/badge.svg)](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/factory-systems/actions/workflows/tests.yml)

- **[Case studies](CASE-STUDIES.md)**: the requirement, solution, safeguards and results for the main tools. They are also on [my portfolio](https://mohammed-ghanim-siddiqui.github.io/case-studies/), with recordings.
- **[Portfolio](https://mohammed-ghanim-siddiqui.github.io/)**: recordings of the actual tools, live demos, films and CV.

## Projects

Five of these started in this repository and were later moved to their own. Each one has a live demo and tests.

| Project | Description | Demo |
| --- | --- | --- |
| [Glass Cut Planner](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/glass-cut-planner) | Cutting plans for glass orders | [Open](https://mohammed-ghanim-siddiqui.github.io/glass-cut-planner/) |
| [Gate Ledger](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/gate-ledger) | Offline attendance tracking | [Open](https://mohammed-ghanim-siddiqui.github.io/gate-ledger/) |
| [WhatsApp Sender Guard](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/whatsapp-sender-guard) | Prevents duplicate messages | [Open](https://mohammed-ghanim-siddiqui.github.io/whatsapp-sender-guard/) |
| [Order Intake AI](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/order-intake-ai) | Order extraction with source checking | [Open](https://mohammed-ghanim-siddiqui.github.io/order-intake-ai/) |
| [Solar Gap Finder](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/solar-gap-finder) | Separates plant faults from missing readings | [Open](https://mohammed-ghanim-siddiqui.github.io/solar-gap-finder/) |
| [Resume Evidence Match](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/resume-evidence-match) | Resume matching with evidence | [Open](https://mohammed-ghanim-siddiqui.github.io/resume-evidence-match/) |
| [Lead Audit Desk](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/lead-audit-desk) | Follow-up audit for sales leads | [Open](https://mohammed-ghanim-siddiqui.github.io/lead-audit-desk/) |
| [Safe Publish](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/safe-publish) | Website publishing with rollback | [Open](https://mohammed-ghanim-siddiqui.github.io/safe-publish/) |

## Running the code in this repository

Requires Node 20 or later and Python 3.10 or later. There are no packages to install.

```bash
npm test                          # all 50 tests
npm run demo:cuts                 # compare sheet sizes
npm run demo:gate                 # attendance with network failures
npm run demo:sender               # dry run and live run of a campaign
python3 order-intake/demo.py      # read a sample order
```

## Notes

- The numbers in the demos are sample data. The figures in the case studies come from my project reports.
- The Claude reader in `order-intake` is tested with a mock client, not live API calls.
- The code was developed with AI coding agents.
