# Case studies

Eight of the 30+ tools I have built since May 2026 for Birkan Engineering, a glass and solar manufacturer. I map the work, build, test, launch, support and train staff in English, Hindi and Hinglish. I build by directing AI coding agents and testing what they produce.

Figures come from my project reports up to December 2026. Customer names, amounts and private links are left out.

## WhatsApp outreach

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-whatsapp-dark.svg"><img src="images/card-whatsapp-light.svg" width="560" alt="WhatsApp outreach"></picture>

**The need.** Reach a large contact list from two business numbers, never message anyone twice, and catch every reply.

**What I built.** Two WhatsApp Business numbers running on n8n and the WhatsApp Cloud API, with Google Sheets as the register. Incoming messages get an automatic first reply and land in a call list. On Instagram, a comment with a keyword gets a direct message back. Each Meta ad opens WhatsApp with its own first line, so every chat can be traced to the ad that started it.

**How it stays safe.** Each person is reserved before the API is called. A dry run comes first, and sending pauses when the number's quality rating drops. "Stop messages" is final. Failed sends are never retried automatically.

**Result.** 4,200+ messages sent and 2,200+ delivered, feeding a call list of 876 contacts.

**What I would improve.** Many of the failed sends were held back by the platform. Better consent and smaller, warmer lists matter more than any code.

Try the idea: [live page](https://mohammed-ghanim-siddiqui.github.io/whatsapp-sender-guard/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/whatsapp-sender-guard)

## Gate attendance

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-gate-dark.svg"><img src="images/card-gate-light.svg" width="560" alt="Gate attendance"></picture>

**The need.** Record a whole shift arriving at once, on a guard's phone with a weak signal.

**What I built.** The guard taps a name. The time is saved on the phone at once and uploads in small batches in the background. Supervisors confirm who is present, with a photo.

**How it stays safe.** Every tap has its own request ID, so a repeated upload cannot create a second visit or change the time. Corrections need a reason and sit beside the original entry.

**Result.** 102 workers in 11 departments, in live use since November 2026, with 3,600+ entries and exits. 136 automated tests.

Try the idea: [live page](https://mohammed-ghanim-siddiqui.github.io/gate-ledger/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/gate-ledger)

## Order Studio

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-orders-dark.svg"><img src="images/card-orders-light.svg" width="560" alt="Order Studio"></picture>

**The need.** Turn a PDF invoice into a production order without retyping sizes, quantities and fabrication notes.

**What I built.** A studio that reads the PDF, or uses OCR on a scan, and turns it into an editable production order. The source page stays open beside the extracted fields.

**How it stays safe.** Nothing goes out until a person has reviewed it. If the underlying information changes, the earlier approval is cleared.

**What I would improve.** It works as a workspace with drafts and exports. A shared order database, with one ID that follows an order all the way through, is the next step.

Try the idea: [live page](https://mohammed-ghanim-siddiqui.github.io/order-intake-ai/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/order-intake-ai)

## Document centre

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-documents-dark.svg"><img src="images/card-documents-light.svg" width="560" alt="Document centre"></picture>

**The need.** Show staff one current version of every invoice, quotation and test certificate.

**What I built.** Online editors with automatic numbering, and one register that links every document to its earlier versions. Test certificates fill themselves in from the invoice and wait for quality approval.

**How it stays safe.** Each PDF is matched to a hash of its data. The register keeps showing the last good version while a new one is built and checked.

**Result.** 414 current documents tracked, 318 PDFs checked for integrity, 190 automated checks passed.

Try the idea: [live page](https://mohammed-ghanim-siddiqui.github.io/safe-publish/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/safe-publish)

## Hiring desk

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-hiring-dark.svg"><img src="images/card-hiring-light.svg" width="560" alt="Hiring desk"></picture>

**The need.** Compare a stack of resumes with one job, and be able to explain every score afterwards.

**What I built.** A desk that compares a resume with the job, shows the exact line behind each point, and carries the candidate through to interview papers and forms. It reads English, Hindi and Hinglish.

**How it stays safe.** The scoring uses written rules, not a model, so every score can be explained. Resumes stay in the browser. HR makes the decision.

**Result.** On 38 made-up resumes I had not used for tuning, the first suggestion was right on 29. The version before it managed 14.

**What I would improve.** It still undervalues people moving between related trades, and it needs testing on real, consented resumes.

Try the idea: [live page](https://mohammed-ghanim-siddiqui.github.io/resume-evidence-match/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/resume-evidence-match)

## Solar plant data

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-solar-dark.svg"><img src="images/card-solar-light.svg" width="560" alt="Solar plant data"></picture>

**The need.** Follow 75 rooftop plants whose readings sit in several monitoring portals.

**What I built.** Automatic collection from the portals into one register, organised by plant and day, with a performance dashboard on top.

**How it stays safe.** A missing reading is shown as missing. Counting it as zero would make a healthy plant look broken.

**Result.** 75 plants. Of 14,030 plant-days on record, 11,097 were collected automatically.

Try the idea: [live page](https://mohammed-ghanim-siddiqui.github.io/solar-gap-finder/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/solar-gap-finder)

## Lead audit desk

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-leads-dark.svg"><img src="images/card-leads-light.svg" width="560" alt="Lead audit desk"></picture>

**The need.** Check the team's follow-up rules across a lead export of more than 60,000 rows.

**What I built.** A single page that loads the export and checks it against the team's own rules: same-day entry, 48-hour follow-up, a reason for every lost lead. It prepares reminders and a weekly report.

**How it stays safe.** The page ships with no lead data. Everything is processed and kept in the user's own browser.

**Result.** The full export loads in about three seconds.

Try the idea: [live page](https://mohammed-ghanim-siddiqui.github.io/lead-audit-desk/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/lead-audit-desk)

## Training academies

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-training-dark.svg"><img src="images/card-training-light.svg" width="560" alt="Training academies"></picture>

**The need.** Give new staff the same grounding in glass and solar, in the language they are most comfortable with.

**What I built.** Two online academies with short lessons, films, games and daily practice, in English, Hindi and Hinglish. Staff sign in by email and can carry on from any device.

**Result.** 68 lessons across glass and solar, with completion records. Hands-on skill is still judged on the shop floor.

## Films drawn in code

<a href="https://mohammed-ghanim-siddiqui.github.io/#films"><img src="images/films.webp" width="100%" alt="Forty-five short films playing side by side: newspaper cut-outs, a burning sun, a cat in a police line-up, breaking glass"></a>

**The need.** Explain glass and solar to customers who will never visit the factory.

**What I built.** More than 160 short films, drawn in code with Claude: product films, installation guides, 3D rooftop solar sites, glass science, a newspaper called The Birkan Times and a set of lifelike 3D reels. They have music, sound and voices in English and Hinglish.

**How it stays consistent.** After the first thirty, I packed the method into a Claude plugin: five skills, a 3D engine for factory sites, twenty drawing styles, a bank of sourced facts, and a critic agent that can review a film without having seen it made.

[Watch the newest 45](https://mohammed-ghanim-siddiqui.github.io/#films)
