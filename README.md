# Coquille Agent Skill

Coquille Agent Skill is a French tutor that works alongside [Coquille](https://github.com/waynewbishop/quiver-demo-coquille), the French journaling app that checks your writing like a compiler. Coquille flags mistakes as you type, and you fix them. The tutor teaches what a checker can't: it learns your goals and level, gives a short lesson each day, reviews your finished entries for French that's correct but doesn't sound natural, and turns your real mistakes into tomorrow's practice.

It works in chat or by voice, including hands-free in the car. Your progress lives in plain Markdown files that you own, in a folder on your computer or a GitHub repository, so it moves with you to any assistant.

## What is Coquille?

Coquille is a French writing journal for iPhone, iPad and Mac. You write about your day in French, and it checks each sentence as you type, the way a compiler checks code. When it flags a phrase, tap it to see the rule, then try the fix yourself or reveal it if you're stuck. Once an entry is clean, you can listen to it read aloud in French, ask what a phrase means, and switch on the English translation. A painting can set the scene when you're not sure what to write about.

It doesn't write French for you. You do the writing, and Coquille makes sure you notice every mistake. Coquille is in beta and needs iOS 27, iPadOS 27 or macOS 27: see [Coquille's page](https://github.com/waynewbishop/quiver-demo-coquille) to join.

You can use this tutor without Coquille, pasting your French straight into the chat, but the two are built to work together.

## The learning cycle

The tutor and Coquille work as one loop. Each turn of it takes about fifteen minutes of lesson and a short piece of writing, and each turn feeds the next.

```text
   lesson ──▶ homework ──▶ write in Coquille ──▶ review
     ▲                                             │
     └──────────── your mistakes ◀─────────────────┘
```

1. **Lesson.** Ten to fifteen minutes by chat or voice, hands-free if you're driving: a warm-up in French, one new point, practice with gentle correction, and a recap. One or two new words at most.
2. **Homework.** The lesson ends with a paste-ready Coquille snippet: a few review phrases, the new point, short prompts, and a page in a book you already own when one covers it.
3. **Write in Coquille.** You write the French yourself. Coquille flags each mistake and names the rule, and you fix it. Nothing writes the sentence for you.
4. **Review.** Share the finished entry into the chat, notes included. The tutor answers your `//: ask`, `//: check` and `//: natural` markers, explains what's correct but not natural, and gives back the corrected entry. Then it offers a rewrite: you can write the entry again yourself, which helps the corrections stick.
5. **Back to the lesson.** Your real mistakes go into a review list. The ones that keep coming back become the next warm-ups and lessons, so the course follows what you actually write.

Around the loop:

- **Setup, once.** The tutor explains the cycle, asks why you're learning French and by when, how much time you have, and where you are now, with a short level check. Books you already own become extra reading; it never recommends one.
- **A weekly report** of words learned, words written, recurring mistakes and next week's focus, with an entry from a month ago beside a recent one so you can see how far you've come. Something counts as learned only when you get it right, unprompted, on two different days.
- **Your files.** Vocabulary, sessions, homework and journal counts live in plain Markdown that you own, in a folder or a GitHub repository, so your history moves with you to any assistant.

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

On the Claude website and the desktop and mobile apps, a skill is added as a ZIP file.

1. Download `coquille-agent-skill-<version>.zip` from the [latest release](https://github.com/waynewbishop/coquille-agent-skill/releases/latest). Don't unzip it.
2. In Claude, open **Customize > Skills**, add the ZIP and switch the skill on. Code execution must be on as well.
3. To keep your files between conversations, use it in a project with a connected folder or GitHub repository; otherwise the tutor ends each session with a summary to bring back next time.

[Claude custom skill packaging](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).

To build the ZIP yourself from a checkout, keep `coquille-agent-skill/` as its top-level folder and leave out the Codex-only `agents/` folder:

```bash
(cd coquille/skills && zip -r ../../coquille-agent-skill.zip coquille-agent-skill -x 'coquille-agent-skill/agents/*' '*/.DS_Store')
```

## Codex

Copy the [skill folder](coquille/skills/coquille-agent-skill/) to `.agents/skills/coquille-agent-skill` in your French repository, or to `~/.agents/skills/coquille-agent-skill` for your account. Invoke it with a prompt such as:

> Use $coquille-agent-skill to give me today's French lesson.

## Repository layout

- [`coquille/skills/coquille-agent-skill/SKILL.md`](coquille/skills/coquille-agent-skill/SKILL.md) is the entry point. It picks one of four modes: setup, lesson, review or report.
- [`references/`](coquille/skills/coquille-agent-skill/references/) holds the method: the welcome, onboarding and level check, the syllabus, the daily session, Coquille's homework format and what its checker covers, reviews, progress and voice mode.
- [`templates/`](coquille/skills/coquille-agent-skill/templates/) holds the starting files for a new learner.
- [`coquille/evals/`](coquille/evals/) holds behavioural scenarios and rubrics for setup, reviews with markers, the homework format, and a negative case. Run them with `claude plugin eval ./coquille --allow-tools Read Write Edit Bash WebFetch --no-publish`.

## License

Coquille Agent Skill is available under the [Apache License 2.0](LICENSE). The skill collects no data; see the [privacy policy](PRIVACY.md). Coquille and the Coquille shell icon are trademarks of Arbutus Software Corporation; the Coquille app itself has its own license.
