---
name: carousel
description: Builds carousels and document posts (Instagram, LinkedIn, Facebook, Threads) from a topic or a script - one idea per slide, a cover that stops the scroll, progress cue, one call to action on the last slide - exported as PNG slides and an image-only PDF in the creator's brand. Use for "make a carousel", "turn this into slides", "LinkedIn document post", "cheat sheet".
---

# Carousel

Scripts: `${CLAUDE_PLUGIN_ROOT}/scripts` (S). Template: `${CLAUDE_PLUGIN_ROOT}/templates/carousel/slides.json`.
Read AGENTS.md, studio/voice.md and studio/taste.md first.

## Steps
1. **Concept first**: name the shape of the idea (steps, a comparison, myths vs facts, a list of tools, a calculation) and one visual thread that runs through every slide (a progress bar, a running total, one object that changes).
2. **Copy**: 5 to 10 slides. Cover: a promise in 8 words or fewer plus a small kicker ("SAVE THIS", a number). Body: one idea per slide, 12 to 30 words. Last slide: the one CTA with the handle. Facts go in facts.md.
3. **Write** posts/NNN-slug/slides.json (kinds: cover, body, list, quote, cta).
4. **Build**: `python3 S/carousel.py slides.json out/` makes out/carousel-vNNN/ with slide-NN.png and carousel.pdf.
   - Needs a headless browser (Playwright, free, Apache-2.0). If missing, offer to install it, or hand over the HTML files.
   - Size and fonts come from studio/brand.json (`carousel.width`, `carousel.height`, default 1080x1350).
5. **Look** at every PNG. Check: text at least 26 px, contrast 4.5:1 (`S/contrast.py`), nothing cut at the edges, the cover reads in one second at phone size.
6. Custom designs: copy `templates/carousel/slide.html` into the post folder and edit it there; keep brand values as CSS variables.
