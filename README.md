# AI Wrapped

A Codex skill for turning AI chats, project files, and creator notes into a personal year in review. Follow one idea from the first request through the edits that changed it, then show what it became.

With a few memories, the skill writes a short sequence of cards. Richer sources can support an interactive HTML story with chapters, a date picker, a quiz, and a downloadable recap image. The story works offline.

## My AI Wrapped 2026

[**Play the full story at wrapped.getlitter.cloud ↗**](https://wrapped.getlitter.cloud)

[![Karen from Finance’s AI Wrapped 2026 cover with a multicolored chrome sculpture](docs/screenshots/cover.jpg)](https://wrapped.getlitter.cloud)

I wanted to see how a year of conversations turned into apps, visual identities and DJ sets. I built a 39-scene story as **Karen from Finance**, with chapters for ChatGPT, Grok and Claude. The final chapter brings them together. Zoom ChatFX, for example, turned up in all three recaps. I gave it one project history so you can follow what each tool contributed.

| ChatGPT · Explore the year | Grok · Compare design briefs |
| --- | --- |
| [![Green activity calendar with June 7 selected](docs/screenshots/calendar.jpg)](docs/screenshots/calendar.jpg) | [![Blue chapter showing the first of six visual identities](docs/screenshots/design.jpg)](docs/screenshots/design.jpg) |
| I mapped 3,177 saved files by day. Switch between uploads and generated files, then select a date to see what I was working on. | I put six visual identities side by side. Switch briefs to see how I changed the art direction for a media player, a dark interface and other projects. |
| **Claude · Follow a release** | **Overall · Take the quiz** |
| [![NightShift Manager release history and related projects](docs/screenshots/nightshift.jpg)](docs/screenshots/nightshift.jpg) | [![The opening question in the five-question Karen quiz](docs/screenshots/quiz.jpg)](docs/screenshots/quiz.jpg) |
| I traced NightShift Manager from a May review of v3.0.0 to the December 15 release of v4.15.3. | I turned details from the year into five questions. Play along, then save a recap card at the end. |

### The soundtrack

I also brought in six mixes from *The Financial Report*. Pick a record in the ChatGPT chapter to hear the set on SoundCloud.

[![Six playable records from The Financial Report, each with its own sleeve artwork](docs/screenshots/mixes.jpg)](https://wrapped.getlitter.cloud)

## What you can make with the skill

- **A short personal recap.** Start with a handful of prompts and revisions. Turn a recurring habit, an unexpected detour and a finished piece into screenshot-ready cards.
- **An interactive portfolio.** Give each project a chapter. Add dates, a quiz and links to work people can try. The included renderer produces a single offline HTML file with a downloadable PNG recap.
- **A cross-tool retrospective.** Match project names across exports, trace who contributed what and count shared work once. Use the local counter for activity patterns when you have timestamped records.
- **A version for another medium.** Ask for a storyboard, a short video script, image prompts or JSON for your own renderer.

The screenshots show my custom edition. Its chrome animations, filterable calendar grid and SoundCloud player are custom features. The [starter template](assets/story.html) uses a simpler date picker and runs without external services. See the [build guide](references/build.md) for ways to customize it.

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
