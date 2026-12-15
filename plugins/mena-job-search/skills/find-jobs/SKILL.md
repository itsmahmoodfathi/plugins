---
name: find-jobs
description: Searches Egyptian, Gulf and remote job boards and company career pages for jobs that fit the user's profile, removes duplicates, closed and suspicious posts, scores each one quickly and writes a ranked shortlist to the tracker. Use for "find jobs", "search jobs for me", "any new jobs", "scan LinkedIn and Wuzzuf", or a weekly job search run.
---

# Find jobs

## Before searching
1. Open the workspace (rules in the job-search-setup skill) and read `AGENTS.md`, `profile/PROFILE.md`, `sources.md` and `applications/TRACKER.md`.
2. Read the mena-market-guide skill: `references/boards.md` for each market in the profile and `references/red-flags.md`.
3. Build the query set: each target title in English, plus Arabic where the market uses Arabic ads, times each city or "remote". Add 2 to 3 close titles employers use for the same work. Keep it under 20 queries.

## Search
Use the best access available, in this order, and say which one you used:
1. **The user's own browser**, if a browser tool is connected (for example Claude in Chrome): open each board's search page with filters (location, "past week", seniority), read the results and each promising post. This sees what the user would see when signed in. Only read; never apply, message, save or change anything on the site.
2. **Web search** with board-scoped queries, for example `site:wuzzuf.net/jobs "data analyst" Cairo`, `site:linkedin.com/jobs "financial analyst" Riyadh`, `site:bayt.com "HR business partner" Dubai`.
3. **Career pages** of companies in `sources.md`. Many use public ATS pages (Workday, SuccessFactors, Greenhouse, Lever, Oracle Taleo). Read the listing page directly.
Respect each site's terms: no mass scraping, no logging in on the user's behalf, no bypassing limits. If a site blocks access, skip it and say so.

## For every job found
1. Record: company, title, city and work model, link, date posted (or first seen), salary if shown, source.
2. Drop it if: already in TRACKER.md (same company and title, or same link); closed or "no longer accepting applications"; posted more than 30 days ago (keep only if the user asked for older); fails a dealbreaker in PROFILE.md; hits a "Stop" red flag.
3. Quick score 1 to 5 from the title, seniority, location and the first requirements, against PROFILE.md and master-cv.md:
   - 5: strong match, apply this week
   - 4: good match, worth a tailored CV
   - 3: possible, one real gap
   - 2: stretch or weak signal
   - 1: wrong field or level
4. Note one line of why, and any hard filter in the ad (nationality, gender, age, military status, licence, Arabic level).

## Output
1. Append rows with status `Found` to `applications/TRACKER.md` for every job scored 3 or more.
2. Reply with the top 10 as a numbered list: score, title, company, city, one line of why, the link. Under it, one line each for: how many were found, dropped as duplicates, closed, red flags, low score.
3. Next steps for the user, numbered: which 1 to 3 to run through `apply-to-job` first, and anything to confirm.
4. Update the "Saved searches" table in `sources.md` with today's date.

## Weekly run
If the user wants this weekly, suggest a scheduled task in their tool (Claude Code scheduled tasks, or a calendar reminder) that runs `find jobs` and only reports new jobs scored 4 or 5.
