# Coquille Agent Skill

Coquille Agent Skill is a French tutor that works alongside [Coquille](https://github.com/waynewbishop/quiver-demo-coquille), the French journaling app that checks your writing like a compiler. Coquille flags mistakes as you type, and you fix them. The tutor teaches what a checker can't: it learns your goals and level, gives a short lesson each day, reviews your finished entries for French that's correct but doesn't sound natural, and turns your real mistakes into tomorrow's practice.

It works in chat or by voice, including hands-free in the car. Your progress lives in plain Markdown files that you own, in a folder on your computer or a GitHub repository, so it moves with you to any assistant.

## How it works

1. **Setup, once.** The tutor explains the loop, then asks why you're learning French and by when, how much time you have, and where you are now, with a short level check. Books you already own become extra reading. It never recommends one.
2. **A daily lesson.** Ten to fifteen minutes: a warm-up in French, one new point, practice with gentle correction, and a recap. Then a paste-ready Coquille homework snippet.
3. **You write in Coquille** and fix everything it flags.
4. **A review.** Use Share Text in Coquille to send the finished entry, notes included, into the chat. The tutor answers your `//: ask`, `//: check` and `//: natural` markers, explains a few points, and gives back the corrected entry.
5. **A weekly report** of words learned, words written, recurring mistakes and next week's focus.

French only, like Coquille.

## Claude Code

Add this repository as a marketplace and install its plugin.

```text
/plugin marketplace add waynewbishop/coquille-agent-skill
/plugin install coquille@coquille-agent-skill
```

Then start with a message such as "Let's set up my French" or "Today's lesson". To try the plugin for one session from a checkout, start Claude Code with `claude --plugin-dir ./coquille`.

[Claude Code skills documentation](https://code.claude.com/docs/en/skills), [plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference).

## Claude.ai

From the repository root, package the skill in a ZIP with `coquille-agent-skill/` as its top-level folder.

```bash
(cd coquille/skills && zip -r ../../coquille-agent-skill.zip coquille-agent-skill -x 'coquille-agent-skill/agents/*' '*/.DS_Store')
```

Upload the ZIP under **Customize > Skills** and enable it. To keep your files between conversations, use it in a project with a connected folder or GitHub repository; otherwise the tutor ends each session with a summary to bring back next time.

[Claude custom skill packaging](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).

## Codex

Copy the [skill folder](coquille/skills/coquille-agent-skill/) to `.agents/skills/coquille-agent-skill` in your French repository, or to `~/.agents/skills/coquille-agent-skill` for your account. Invoke it with a prompt such as:

> Use $coquille-agent-skill to give me today's French lesson.

## Repository layout

- [`coquille/skills/coquille-agent-skill/SKILL.md`](coquille/skills/coquille-agent-skill/SKILL.md) is the entry point. It picks one of four modes: setup, lesson, review or report.
- [`references/`](coquille/skills/coquille-agent-skill/references/) holds the method: the welcome, onboarding and level check, the syllabus, the daily session, Coquille's homework format and what its checker covers, reviews, progress and voice mode.
- [`templates/`](coquille/skills/coquille-agent-skill/templates/) holds the starting files for a new learner.
- [`scripts/journal_stats.py`](coquille/skills/coquille-agent-skill/scripts/journal_stats.py) reads a Coquille journal backup and counts the French in each entry, leaving out notes the way Coquille does.
- [`coquille/evals/`](coquille/evals/) holds behavioural scenarios and rubrics for setup, reviews with markers, the homework format, and a negative case. Run them with `claude plugin eval ./coquille --allow-tools Read Write Edit Bash WebFetch --no-publish`.

## License

Coquille Agent Skill is available under the [Apache License 2.0](LICENSE). The skill collects no data; see the [privacy policy](PRIVACY.md). Coquille and the Coquille shell icon are trademarks of Arbutus Software Corporation; the Coquille app itself has its own license.
