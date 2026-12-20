# AI Wrapped

A Codex skill for turning AI chats, project files, and creator notes into a personal year in review. Follow one idea from the first request through the edits that changed it, then show what it became.

With a few memories, the skill writes a short sequence of cards. Richer sources can support an interactive HTML story with chapters, a date picker, a quiz, and a downloadable recap image. The story works offline.

[See my AI Wrapped](https://wrapped.getlitter.cloud)

## Use in Codex

Clone this repository into your project's skills directory from the project root.

```sh
git clone https://github.com/chicksonspeed/ai-wrapped.git .agents/skills/ai-wrapped
```

Open a Codex chat in the project and try this prompt.

> Use $ai-wrapped to make a private preview of my year with AI. Follow one project across tools, show a revision that changed the outcome, and give me an award based on my habits. Use the records I supplied and flag any gaps.

The [skill instructions](SKILL.md) cover intake, evidence, storytelling, privacy, and delivery.

## Run the fictional demo

From the repository root, use Python 3.9 or later.

```sh
python3 scripts/render.py examples/story.json demo.html
```

Open the generated HTML file in a browser. Use the arrow keys to advance and choose **Save recap** on the last slide to download a PNG.

## Make your own edition

- [Research and counting](references/sources.md) explains how to map a provider export to normalized events for the local counter. Check the source format before counting.
- [Story and formats](references/story.md) covers editorial choices, voice, share cards, and video scripts.
- [Build and test](references/build.md) describes the public JSON format, offline renderer, and delivery checks.

Keep personal exports and private evidence outside version control. The entire audience record is embedded in the HTML. Review every field before sharing it.
