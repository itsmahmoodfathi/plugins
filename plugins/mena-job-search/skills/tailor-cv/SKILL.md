---
name: tailor-cv
description: Builds a tailored, ATS-safe CV for one job in English or Arabic from the user's master CV, using only true facts, then exports .docx and .pdf and runs an ATS check with the job's keywords until it passes. Use for "tailor my CV", "make a CV for this job", "ATS check my CV", "translate my CV to Arabic", or after evaluate-job says Apply.
---

# Tailor the CV

## Inputs
- The job folder `applications/YYYY-MM Company - Role/` with `JD.md` and `FIT.md`. If FIT.md is missing, run the evaluate-job skill first.
- `profile/master-cv.md`, `profile/claims.md`, `profile/story-bank.md`, `profile/PROFILE.md` (CV language, photo, pages).

## Rules
- Facts come only from the master CV, the story bank or the user's words in chat. No new tool, title, number, employer or date. If a keyword in FIT.md is not true for the user, it stays out.
- Change only: the title line under the name (match the job title if it is true), the 3-line summary, the order of skills, which bullets show and in what order, and the wording of bullets (use the post's exact phrases where they are true).
- One column. Standard headings. Contact in the body, not the page header. No tables, text boxes, icons or skill bars. Dates in one style, for example "Jan 2024 - Present".
- Length: 1 page under 5 years of experience, 2 pages otherwise.
- Language follows PROFILE.md: English, Arabic, or the language of the ad. An Arabic CV is written natively (formal Modern Standard Arabic, natural business wording), not translated word by word; keep tool names in Latin script (Power BI, SQL, SAP).
- Photo only if PROFILE.md says yes and the employer expects one (common in some Gulf and Egyptian ads). Default no.
- File name: "Firstname Lastname CV" (.docx and .pdf). The folder already names the company and role.
- Plain human wording. No em dashes, no "results-driven", "passionate", "dynamic", "leveraged", "spearheaded".

## Build
1. Write `cv.md` in the job folder, in the master CV's format (`## Contact`, `## Summary`, `## Experience` with `### Title | Company | City | Dates`, bullets, and so on).
2. Save the keyword list from FIT.md (true ones only) to `keywords.txt`, one per line.
3. Export: `python3 <this skill>/scripts/build_cv.py "<job folder>/cv.md" --out "<job folder>/Firstname Lastname CV"`. It writes .docx, and .pdf when LibreOffice is installed. Without Python, paste cv.md into Word or Google Docs with plain headings and bullets, then export PDF.
4. Check: `python3 <this skill>/scripts/ats_check.py "<job folder>/Firstname Lastname CV.pdf" "<job folder>/Firstname Lastname CV.docx" --keywords "<job folder>/keywords.txt" --out "<job folder>/ats-report.md"`.
5. Fix every FAIL and rerun until it passes. Coverage target 70% or more of the true keywords. Never add an untrue keyword to raise the score.
6. Hiring-manager pass: reread the CV as the hiring manager in FIT.md. Does the top third answer the 3 doubts? Fix what the facts allow; leave the rest for interview prep.
7. If PDF export or Python is not available, say so and give the user the steps to export it themselves.

## Output
Record the coverage and result in FIT.md. Reply with: the CV files (attach or link), coverage, what changed from the master in 3 to 6 lines, the remaining gaps, and the next step (usually `outreach`).
