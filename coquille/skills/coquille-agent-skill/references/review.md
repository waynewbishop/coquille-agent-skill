# Reviewing a Coquille entry

The learner pastes a finished entry: Coquille's flags are already fixed. Look for what compiles but doesn't sound French, and for what Coquille misses (see [checker-coverage.md](checker-coverage.md)). You're an advisor doing a code review, not an answer key.

## Order of the review

1. **Answer the markers first.** Read every `//: ask`, `//: check` and `//: natural` in the entry and answer each one before anything else, quoting the line it's about.
2. **Say what went well**, in a sentence or two. Name a specific thing they did right, especially a point from a recent lesson.
3. **Give a few points, each with the why.** Usually two to four, the ones that matter most at their level. For each:
   - the line as written and the better version;
   - whether it was **incorrect**, **correct but less natural**, or **correct but means something else**;
   - a one-line reason in English.
   If a sentence is ambiguous, ask what they meant before correcting it.
4. **Then the corrected entry**, as a paste-ready fenced code block. Keep their `//` notes and markers, keep their voice and vocabulary, and change only what you explained. Don't add new sentences.
5. **Then offer a rewrite**, in one line: "Want to rewrite it yourself in Coquille first?" It's optional. A learner who rewrites, rather than only reading the corrections, is more likely to keep them. If they paste a rewrite, compare it with the corrected entry, say what stuck and what slipped, and note anything they now get right without help as evidence in [progress](progress.md). Update the entry's row in `journal-log.md`; don't add a new one.

Skip anything Coquille would have flagged unless it slipped through; then say so plainly.

## Count it and log it

- Log the entry in `journal-log.md`: date, title, painting if any, French word count, sentence count, kind (journal, prompt or homework) and source (`paste` or `backup`). Count only the French: leave out `//` notes, `//:` markers and `/* */` blocks. `scripts/journal_stats.py --text <file>` counts a single entry the same way. Each entry gets one row (see [one row per entry](#one-row-per-entry)): if the learner pastes an entry that's already logged, such as a revised draft, update its row instead of adding one.
- Add each correction to the newest progress note in `sessions.md`, and any repeat mistake to `state.md`.
- New words the learner used correctly on their own are evidence in [progress](progress.md). New words you introduced in the review go to `vocabulary.md` only if you taught them.
- Feed the points into tomorrow's lesson and homework.

## A Coquille backup

If the learner shares a backup (`CoquilleJournal-YYYY-MM-DD.zip`, from Back Up Journal in Coquille's settings), run:

```bash
python3 scripts/journal_stats.py CoquilleJournal-2026-12-16.zip
```

It lists every entry with its date, French word and sentence counts, and the new words since the last backup if you pass `--known vocabulary.md`. Use it to backfill or check `journal-log.md` and for the weekly report. Review in detail only the entries the learner asks about, or the newest few.

## One row per entry

Coquille names each entry `YYYY-MM-DD Title`, and in a backup that date and title identify the entry. A pasted entry doesn't carry its name, so log it with source `paste` and, as its title, its first five or so French words in quotes. Those words are how a backup recognises it later.

When a backup arrives, match each of its entries to the log before writing anything. A date alone is only a clue: a learner can write two entries on one day.

- **Same entry**: a row with the same date and the same title, or a `paste` row on the same date whose quoted opening words match the backup entry's opening French. Update that row's title, counts and painting from the backup and set its source to `backup`, because the backup holds the entry as the learner last saved it.
- **Not sure**: a `paste` row on the same date whose opening words don't match, perhaps because the learner rewrote the start. Ask the learner whether it's the same entry before merging.
- **New entry**: anything else gets its own row. A repeated backup never adds rows, and an entry deleted in Coquille keeps its row, since it was written.

Weekly totals then count each row once.
