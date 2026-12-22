# Questions-only archive

All 266 saved scans have been classified. See [coverage](coverage.md) and [exclusion reasons](scan_dispositions.json). The 405 records include five placeholders for questions on missing pages. Some earlier entries have normalized wording or formatting. Check [review.md](../review.md) for 150 records with uncertain text or metadata. Keep both Q2 entries in CS3002 Fall 2026 Sessional I. The numbering repeats on the printed exam.

Run these commands from the repository root after correcting questions.json.

```sh
python tools/render_question_progress.py
python tools/render_question_pdf.py
python tools/render_scan_reports.py
```

The compendium and its older IN PROGRESS filename both come from questions.json. Review images link to original scans, which may show personal fields or handwriting.

`pilot-01/old-vs-new.md` records the approved 10-question pilot. `pilot-01/prepared/` and `batch-02/prepared/` are non-generative resized copies. Prepared images can contain handwriting or identifying fields because they preserve source context; handwritten work is excluded from question text. See `perceptual-duplicate-candidates.json` for similarity candidates. Hash similarity is not proof of identity and no originals have been removed.

## Earlier source checks

Source collection is incomplete. A live Dropbox DAA folder check found three filenames missing from the earlier download manifest: a two-page Spring 2026 final and a Spring 2026 sessional, all for Qasim Jan. These three images were downloaded, compared with archived papers using perceptual hashes, visually inspected, and added without replacing originals. The nearest archived image hashes differed by at least 18 bits. A later recheck of the PPIT Dropbox folder showed the same 15 images; no new labeled 2025 or 2026 final appeared. In the current batch, the visible portion of the Dropbox SDA folder matched names in the earlier manifest; the entire folder was not re-enumerated. A Facebook search for software design finals showed unrelated and previously represented algorithms posts, including Qasim Jan's Spring 2026 final. Facebook checks were not exhaustive. Other folders and both shares still need a complete comparison; no comprehensive missing-source list can yet be claimed.


## Latest checks and download priorities

The original Dropbox inventory contains 270 image files plus two configuration files. The saved download log covers the image files. The three newer DAA pages are also present. A PPIT file preview opened, but the parent link returned an access error. A Facebook group search for Professional Practices in IT showed sessionals including 2025 and 2026. It did not verify a new final. Uncaptioned photos and comment threads are not exhaustively covered.

- CS4001 — 2025 and 2026 finals, Fall 2021 Sessional I page 2 and a sharper Spring 2017 Sessional I Q2(c).
- CS2009 — Spring 2018 final pages 5 and 7, December 2022 final pages showing Q2, Q3, Q15 and Q16, and a clearer Spring 2016 Sessional I Q2–3.
- CS3004 — September 2025 Sessional I page containing Q3.

Check the [PPIT inventory](../reports/PPIT%20Paper%20Summary.md) for duplicate copies and term conflicts.
