---
name: apply-to-job
description: The full flow for one job, from link to a ready application: checks the post, evaluates fit, builds the tailored ATS-safe CV, drafts outreach and stops for the user's yes before anything is submitted or sent. Use when the user pastes a job link and says "apply", "prepare my application", or "do the whole thing for this job".
---

# Apply to a job (full flow)

Act as a senior recruiter and hiring manager for this role. The goal is an application that a human and an ATS both rate highly, built only from true facts.

## Steps
1. **Workspace:** open it and read `AGENTS.md` (job-search-setup skill if none exists).
2. **Evaluate:** run the evaluate-job skill. It creates the job folder, `JD.md` and `FIT.md`. If the verdict is Skip, stop and say why in two lines.
3. **CV:** run the tailor-cv skill. It builds the CV, exports .docx and .pdf, and runs the ATS check until it passes.
4. **Outreach:** run the outreach skill for the referral ask, the connection note and the recruiter message.
5. **Application form answers**, if the form has questions: draft each answer from the profile and FIT.md in `NOTE.md`. Questions about salary, notice period, nationality, visa or military status use PROFILE.md; anything not there is asked, not guessed.
6. **Tracker:** set the row to `Ready`.

## Stop
Reply with a short numbered checklist:
1. The verdict and score in one line.
2. The CV files, ATS coverage, and the 2 to 3 main changes.
3. The gaps and how the note handles them.
4. Exactly what the user does next: where to click Apply, which file to upload, which message to send to whom, in order, with copy-ready text.

Never submit a form, upload a file, send a message or connect with anyone. If a browser tool is connected, it may open the form and fill fields only when the user asks, and must stop before the final Submit for the user to press it. After the user says they submitted, run track-applications to log it.
