# Case studies

These are eleven of the 30+ internal tools I have built since May 2026 for Birkan Engineering, a glass and solar manufacturer, along with the marketing films. I am the only engineer on the project. My work includes understanding the process, development, testing, rollout, support and staff training. I develop with AI coding agents and test the results myself.

The figures come from my project reports and the live registers, up to 27 December 2026. Customer names, amounts and private links are not included.

## Railway invoice register

<a href="https://mohammed-ghanim-siddiqui.github.io/#railway"><img src="images/railway-register.webp" width="100%" alt="A recording of the railway invoice register with sample data: an invoice is added from its PDF, a warranty claim is followed, and the auditor checks the entry"></a>

**Requirement.** Birkan makes window glass for Indian Railways. Railway invoices and payments were recorded by hand in three registers, and more than three people worked with them. Finding what was still due on a bill could take about half a day.

**Solution.** One online register for four financial years. Staff can add an invoice by dropping in its PDF, record payments and deductions against it, and view the same data by invoice, purchase order, date or deduction. Warranty claims are followed from the railway's notice to the refund.

**Safeguards.** The register opens only after a person signs in. There are four roles, and new entries wait for the auditor. If two people change the same invoice, the second save is refused and the newer version is shown. Checked figures can be locked, and the first reading from the book is always kept.

**Results.** 1,577 invoices and 2,214 payment entries moved from the books and compared with each other. By our estimate, finding a pending payment now takes about a minute. The register has been shared by the team since 21 December 2026, with a 59-page guide for new users.

**Next steps.** New payment book pages still reach me as photos once a month. I would like the team to enter payment advices directly instead.

[Watch the recording on my portfolio](https://mohammed-ghanim-siddiqui.github.io/#railway). It shows the actual app with sample data.

## Production Command Center

<a href="https://mohammed-ghanim-siddiqui.github.io/#command-center"><img src="images/command-center.webp" width="100%" alt="A recording of the production dashboard with sample data: the priorities for the day, the order list, one order with its sources, and the calendar of missing reports"></a>

**Requirement.** Give the managers of the glass factory one view of production. Six daily reports come in from the factory, and order details are kept in several Google Sheets that do not always agree.

**Solution.** A dashboard that reads three workbooks every ten minutes. It opens with the priorities for the day, then shows orders by stage, the output of each department and the glass that had to be cut again. Opening an order shows which sheets its information came from.

**Safeguards.** Rows with invalid values are kept out of the totals and listed for correction. A calendar shows which report was missed on which day, and a report that repeats the previous day's figures is marked.

**Results.** The managing director, executive director and general manager open it every day, so they can check production without asking for a report or visiting the factory. The dashboard follows more than 400 orders, from cutting to dispatch. A second one for Eternia, the window division, combines five sources on production, stock, projects and costing. Both open from one admin page that links to 33 tools.

**Next steps.** The figures are only as current as the daily reports, so the next addition is an automatic reminder when a report is missing.

[Watch the recording on my portfolio](https://mohammed-ghanim-siddiqui.github.io/#command-center). It shows the actual dashboard with sample data.

## Railway inspection reports

**Requirement.** Prepare inspection and test reports for railway orders in the formats that the inspectors expect.

**Solution.** I went through 30 earlier reports and found nine recurring formats. The editor keeps the layout of each one fixed and lets staff change the measurements, observations and order details, then print on the company letterhead.

**Safeguards.** Every printed version is stored with its own ID and a copy of its data, so it can be found and printed again.

**Results.** In the first checked batch, 192 of 195 drafts became finished reports. The other three were left out because the source was only a picture, without enough data to support a report.

## WhatsApp outreach

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-whatsapp-dark.svg"><img src="images/card-whatsapp-light.svg" width="560" alt="WhatsApp outreach"></picture>

**Requirement.** Contact a large list of customers from two business numbers, avoid sending duplicates, and collect the replies in one place.

**Solution.** The system runs on n8n and the WhatsApp Cloud API, with Google Sheets as the register. Incoming messages receive an automatic first reply and are added to a call list. On Instagram, a comment with a keyword triggers a direct message. Each Meta ad opens WhatsApp with its own first line, so a chat can be traced back to the ad.

**Safeguards.** Each contact is reserved before the API is called. A dry run is done before every campaign, and sending is paused if the number's quality rating drops. Opt-outs are permanent, and failed sends are not retried automatically.

**Results.** 4,400+ messages sent, 2,300+ delivered, and 923 contacts added to the call list.

**Next steps.** Many of the failed sends were held back by the platform. Better consent records and smaller, more relevant lists would help more than further changes to the code.

Public version: [live demo](https://mohammed-ghanim-siddiqui.github.io/whatsapp-sender-guard/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/whatsapp-sender-guard)

## Gate attendance

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-gate-dark.svg"><img src="images/card-gate-light.svg" width="560" alt="Gate attendance"></picture>

**Requirement.** Record a full shift arriving at the same time, using a guard's phone with a weak signal.

**Solution.** The guard taps a name and the time is saved on the phone immediately. Entries are uploaded in small batches in the background. Supervisors confirm who is present with a photo.

**Safeguards.** Every tap has its own request ID, so a repeated upload does not create a second entry or change the time. Corrections need a reason and are stored next to the original entry.

**Results.** In use since November 2026 for about 100 workers across the factory, with 3,700+ entries and exits recorded and 136 automated tests.

[Recording of the app with sample workers](https://mohammed-ghanim-siddiqui.github.io/#gate). Public version: [live demo](https://mohammed-ghanim-siddiqui.github.io/gate-ledger/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/gate-ledger)

## Order Studio

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-orders-dark.svg"><img src="images/card-orders-light.svg" width="560" alt="Order Studio"></picture>

**Requirement.** Prepare production orders from PDF invoices without retyping sizes, quantities and fabrication notes.

**Solution.** Order Studio reads the PDF, or uses OCR for a scan, and creates an editable production order. The source page stays open next to the extracted fields.

**Safeguards.** Each order is reviewed by a person before it is issued. If the source information changes, the earlier approval is cleared.

**Results.** About 10 orders a day now get a complete summary, compared with 1 or 2 a day before. These are estimates from daily use.

**Next steps.** It currently works as a workspace with drafts and exports. I would like to add a shared order database with one ID that follows an order through every stage.

[Recording of the tool with its sample invoice](https://mohammed-ghanim-siddiqui.github.io/#orders). Public version: [live demo](https://mohammed-ghanim-siddiqui.github.io/order-intake-ai/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/order-intake-ai)

## Document register

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-documents-dark.svg"><img src="images/card-documents-light.svg" width="560" alt="Document register"></picture>

**Requirement.** Give staff one current version of every invoice, quotation and test certificate.

**Solution.** Online editors with automatic numbering, and a register that links each document to its earlier versions. Test certificates are filled in from the invoice and then sent for quality approval.

**Safeguards.** Each PDF is matched to a hash of its data. While a new version is being created and checked, the register continues to show the last approved one.

**Results.** 414 current documents tracked, 318 PDFs checked for integrity, and 190 automated checks passed.

Public version: [live demo](https://mohammed-ghanim-siddiqui.github.io/safe-publish/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/safe-publish)

## Resume screening

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-hiring-dark.svg"><img src="images/card-hiring-light.svg" width="560" alt="Resume screening"></picture>

**Requirement.** Compare a set of resumes with a job description and be able to explain each score later.

**Solution.** The tool compares each resume with the job and shows the line that supports each point. It then helps prepare the interview papers and forms. It works with English, Hindi and Hinglish.

**Safeguards.** Scoring uses written rules instead of a model, so each score can be explained. Resumes stay in the browser, and HR makes the final decision.

**Results.** On 38 sample resumes that were not used for tuning, the first suggestion was correct for 29. The earlier version was correct for 14.

**Next steps.** It still scores people moving between related trades too low, and it needs to be tested on real resumes with consent.

Public version: [live demo](https://mohammed-ghanim-siddiqui.github.io/resume-evidence-match/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/resume-evidence-match)

## Solar data

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-solar-dark.svg"><img src="images/card-solar-light.svg" width="560" alt="Solar data"></picture>

**Requirement.** Track 75 rooftop plants whose readings are spread across several monitoring portals.

**Solution.** Readings are collected automatically from the portals into one register, organised by plant and day, with a performance dashboard built on top.

**Safeguards.** Missing readings are shown as missing. Counting them as zero would make a healthy plant look faulty.

**Results.** 75 plants covered. Up to August 2026, 11,097 of the 14,030 daily records had been collected automatically.

Public version: [live demo](https://mohammed-ghanim-siddiqui.github.io/solar-gap-finder/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/solar-gap-finder)

## Lead audit

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-leads-dark.svg"><img src="images/card-leads-light.svg" width="560" alt="Lead audit"></picture>

**Requirement.** Check the sales team's follow-up rules across an export of more than 60,000 leads.

**Solution.** A single page that loads the export and checks it against the team's rules: same-day entry, follow-up within 48 hours, and a reason for every lost lead. It also prepares reminders and a weekly report.

**Safeguards.** The page does not contain any lead data. The export is processed and stored in the user's own browser.

**Results.** The full export loads in about three seconds.

Public version: [live demo](https://mohammed-ghanim-siddiqui.github.io/lead-audit-desk/), [code](https://github.com/MOHAMMED-GHANIM-SIDDIQUI/lead-audit-desk)

## Training academies

<picture><source media="(prefers-color-scheme: dark)" srcset="images/card-training-dark.svg"><img src="images/card-training-light.svg" width="560" alt="Training academies"></picture>

**Requirement.** Give new staff the same basic training in glass and solar, in the language they are most comfortable with.

**Solution.** Two online academies with short lessons, films, games and daily practice, in English, Hindi and Hinglish. Staff sign in by email and can continue on any device.

**Results.** 68 lessons across glass and solar, with completion records. Practical skills are still assessed on the shop floor.

## Marketing films

<a href="https://mohammed-ghanim-siddiqui.github.io/#films"><img src="images/films.webp" width="100%" alt="Frames from 45 short marketing films playing side by side"></a>

**Requirement.** Explain glass and solar products to customers who may not visit the factory.

**Solution.** I have produced more than 160 short films in code with Claude. They include product films, installation guides, 3D rooftop solar sites, a newspaper-style series called The Birkan Times and a set of realistic 3D reels. The music, sound and voice-over are in English and Hinglish.

**Process.** After the first thirty films, I turned the workflow into a Claude plugin with five skills, a 3D engine for solar sites, twenty visual styles, a set of sourced facts and a review step.

[Watch the 45 most recent films](https://mohammed-ghanim-siddiqui.github.io/#films)

### Marketing desk

<a href="https://mohammed-ghanim-siddiqui.github.io/#marketing-desk"><img src="images/marketing-desk.webp" width="100%" alt="A walkthrough of the marketing desk: a search in Hinglish, three customer questions with their replies, and the full library"></a>

**Requirement.** Help staff find the right film or flyer for a customer and send it.

**Solution.** An internal page that lists 223 films, flyers and print files. Staff can search in English or Hinglish, or choose what the customer said to get a prepared message with a matching film, and then open that message in WhatsApp.

**Safeguards.** The files open only for Birkan accounts. Folders marked "do not post", "old versions" or "on hold" are left out of the list.

**Results.** The page is shared with more than 100 employees, from sales staff to department heads and directors.

[Watch the walkthrough on my portfolio](https://mohammed-ghanim-siddiqui.github.io/#marketing-desk)
