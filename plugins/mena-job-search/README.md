# mena-job-search

**An AI job search assistant built for Egypt and the Middle East.** It finds jobs on the boards people here actually use, tells you honestly if a job fits, builds an ATS-safe CV in English or Arabic for each job, writes the messages, prepares you for the interview and the salary talk, and tracks everything. You stay in control: it never applies, sends or pays anything without your yes.

[العربية](README.ar.md)

## Why another one
Tools like career-ops are excellent, but they are built around the US and European market and mostly around tech roles. Job hunting in Cairo, Riyadh or Dubai has its own rules:

- **Local boards:** Wuzzuf, Forasna, Bayt, NaukriGulf, GulfTalent, LinkedIn and company career pages, searched in English and Arabic.
- **Local filters:** nationality quotas (Saudisation, Emiratisation), professional licences, military status, gender or age lines in ads, Arabic level, relocation and visas.
- **Local money:** net vs gross EGP, social and medical insurance, bonus months, Gulf packages (basic, housing, transport, tickets, end of service), and offers compared on cost of living.
- **Local law basics:** Egypt's Labour Law 14 of 2025 (3-month resignation notice), with official sources and a "check the date" rule for anything that changes.
- **Scam checks:** visa fees, deposit requests, WhatsApp-only offers and unlicensed agents.
- **Arabic CVs done right:** right-to-left layout, numbers and emails kept readable, ATS check that understands Arabic text.
- **Any profession:** accounting, sales, HR, engineering, operations, data, marketing, not only software.
- **No setup wall:** plain Markdown skills plus two small optional Python scripts. No Node, no database, no server.

## What is inside
| Skill | What it does |
|---|---|
| `job-search-setup` | Creates your private workspace from your CV or a 10-minute interview |
| `find-jobs` | Searches your boards, removes duplicates, closed posts and scams, ranks a shortlist |
| `evaluate-job` | One job: gates, requirement-by-requirement evidence, gaps, salary fit, keywords, 1 to 5 score |
| `tailor-cv` | Builds the CV for that job from true facts only, exports .docx and .pdf, runs the ATS check |
| `outreach` | Referral ask, LinkedIn note under 300 characters, recruiter message, WhatsApp, cover letter, follow-up |
| `interview-and-offer` | Likely questions with answers from your stories, mock interview, salary talk, offer comparison |
| `track-applications` | Tracker, follow-up dates in the employer's working days, weekly review |
| `apply-to-job` | The full flow for one job, stopping for your yes |
| `mena-market-guide` | Country notes, boards, red flags, with sources |

Scripts in `skills/tailor-cv/scripts/`:
- `build_cv.py`: Markdown CV to a clean one-column .docx and .pdf (Arabic switches to right-to-left).
- `ats_check.py`: checks a .pdf or .docx for readable text, contact in the body, standard headings, tables, text boxes, columns, images, dates, odd characters and keyword coverage, in English and Arabic.

## Install

**Claude Code**
```
/plugin marketplace add itsmahmoodfathi/work-smarter-kits
/plugin install mena-job-search@work-smarter-kits
```
Update later with `/plugin marketplace update work-smarter-kits`.

**Claude (web or desktop)**: run `python3 scripts/package_skills.py`, then upload the zips from `dist/` as skills in Claude's settings.

**ChatGPT, Gemini, Codex, Cursor or any assistant that reads files**: download this repository, add it to your project, and tell the assistant: "Read AGENTS.md and follow the skill that fits my request."

Python 3 with `python-docx` and `pdfplumber` (`pip install python-docx pdfplumber`) is needed only for the scripts. LibreOffice makes the PDF; without it, export the .docx from Word or Google Docs.

## Start
1. Say: **"set up my job search"** and give it your CV.
2. Say: **"find jobs"**, or paste a job link and say **"apply to this job"**.
3. Read the checklist it gives you, press Apply yourself, then say **"I applied"**.

Try it first on the fictional sample in `examples/sample-workspace/` (Nour Hassan, data analyst, Cairo).

## Your data
Your CV, salary and applications stay in your own workspace folder, outside this repository. Keep that folder private. The plugin never sends anything anywhere by itself; the assistant you use follows its own privacy terms.

## Honest limits
- It reads boards the way you would. It does not mass-scrape, log in for you or bypass limits, so some boards will need your browser or a pasted job.
- Country notes are a starting point, not legal or immigration advice. Laws and quotas change; the skills check sources and dates, and you should too.
- An ATS check is a proxy. A human reads your CV in the end.

## Contributing
Corrections to country notes, new boards and scam patterns are the most useful. See [CONTRIBUTING.md](CONTRIBUTING.md). MIT licence.
