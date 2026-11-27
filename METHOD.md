# METHOD — news-image-20261126 v1

## Research
Thursday 26 November 2026 world news was gathered from live web search
(Reuters, AP, CNN, WSJ, BBC, UN News, market wraps) on the evening of
26 Nov 2026. Every story was checked for its date: events that happened or
were first reported on 26 Nov only. Wednesday's stories (Hormuz tanker
mines, the US tariff proposal, the Ras Tanura claim, the Cairo tanker fire,
the Macy's parade postponement, the 1Password/FinCEN breach disclosures)
were excluded; only Thursday follow-ups with fresh facts were used.
The verified list of 35 stories is in `v1-plan.md` (build dir, not shipped).

## Image
A 1024×1024 broadsheet front page drawn with Pillow (`render_v1.py`):
masthead, hero story (Kuwait), a 3×4 grid of 12 main stories with photo
thumbnails, and a two-column ALSO strip of 22 briefs. The 13 art banners
were generated as fresh documentary-style scenes for this day only (no
text in any image, so nothing can garble), then downsized to 480×320
(hero 480×240), lightly blurred and stored as single-line base64 JPEGs
in `art/` so the PNG stays under the 1 MiB cap and its base64 under the
push limit.

## Determinism
`main.py` copies the pre-rendered `entry.png` to the output path, so both
grader runs write identical bytes. Verified locally: two runs produce the
same sha256 as `entry.png`.
