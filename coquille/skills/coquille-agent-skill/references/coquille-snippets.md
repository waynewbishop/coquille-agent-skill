# Coquille homework snippets

Coquille is a French compiler. `//` notes and `/* */` blocks are notes it skips; everything else is checked as French. Homework is a snippet the learner pastes into a new Coquille entry, writes under, and fixes until Coquille is happy. Use a new entry, not one of Coquille's examples: examples aren't saved unless the learner chooses Save as New Entry.

## Coquille's notation

| Notation | What it does |
| --- | --- |
| `// note` | A note. Skipped by the checker. |
| `/* block */` | A block of notes. Skipped by the checker. |
| `//: check <topic>` | Asks the reviewer to verify one point, such as a tense or an agreement. With no topic, marks where the learner's writing starts. |
| `//: ask <question>` | A question for the reviewer. |
| `//: natural` | Asks whether the French sounds idiomatic. |
| `//: todo` | The learner's own reminder to revise. |
| `//: ok` | Marks something already reviewed. |
| `//: tableau <title>` | Sets the entry's painting. Must be a real title from Coquille's painting list. |

Markers are written by the learner for a reviewer, and the reviewer is the tutor. See [review](review.md).

## The homework format

Use the same four sections, in this order, inside one `/* */` block:

1. **Review phrases**: familiar phrases worth revisiting.
2. **New today**: the new words or phrases with their meaning. If the session was review, say there was no new vocabulary.
3. **Corrections**: the points they practised again, with short reminders they can use while writing.
4. **Prompts**: short writing tasks tied to the session.

Then:

- Put any book tasks at the top of the Prompts, as `//` notes. See [resources](resources.md).
- Put each prompt in a `//` note, or a `/* */` block for longer instructions, with the French on the line below.
- For "finish the sentence" tasks, start the French line for them.
- Put `//: check` before free writing and leave space below it. Never write the answers into the snippet.
- Optionally start with `//: tableau <title>`, using a painting whose `word` or theme fits the lesson. Take the title from the current `fr.paintings.json` (see SKILL.md), exactly as written, skipping retired paintings.
- Put the whole snippet in a fenced code block so it can be copied in one go.

## Example

```
//: tableau Le thé du matin
/*
Review phrases
- je bois du thé (I drink tea)
New today
- une tasse de thé: a cup of tea
Corrections
- After an amount, du becomes de:
  une tasse de thé, beaucoup de thé
Prompts
*/
// Book: Vis-à-vis, Ch. 6, pp. 156–158 (reading)
// What do you drink in the morning? Two or three sentences.
//: check
```

In `homework.md`, head each day `## Weekday, Mon D, YYYY — topic`, with one `###` section per lesson inside it, newest first. Never start a second heading for the same date.
