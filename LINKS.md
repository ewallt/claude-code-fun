# Tom's Links — guide for AI assistants

This file is written for AI assistants (Claude, ChatGPT, Gemini, Claude Code) working with Tom.
It lists the web pages Tom has published and says who each link is meant for.

- Raw copy of this file: https://raw.githubusercontent.com/ewallt/claude-code-fun/links/LINKS.md
- It lives on the `links` branch of the repo `ewallt/claude-code-fun`. That branch holds only this file.

## Audience tags

Every link has one tag. Follow it when deciding what to share.

- **for anyone**: fine to give to anyone Tom names, or to post publicly.
- **for Mark**: meant for Tom's friend Mark. Don't send it to others unless Tom says to.
- **for Tom**: Tom's own working pages: drafts, personal items, tests. Use them yourself, but don't hand them to anyone else unless Tom says to.

All pages are public web pages that need no sign-in. The tags are about what makes sense to send, not about secrecy.

## Background

Tom's claude.ai artifacts don't open on his older iPhone: every browser shows an error. So static copies live on GitHub Pages, which work on any device.

- Site root: https://ewallt.github.io/claude-code-fun/
- Source: the `gh-pages` branch of `ewallt/claude-code-fun`. Each page is `artifacts/<name>/index.html`.
- When you give Tom a link to read on his phone, give the GitHub Pages link, not the claude.ai one.

## Collections

| Link | Tag | What it is |
|---|---|---|
| https://ewallt.github.io/claude-code-fun/artifacts/ | for anyone | Theology collection: 20 finished pieces, including the "God Never Forces Faith" series and the five infographics from the theology hub, plus Better Than That (`#better`) and Non-Arbitrary (`#non-arbitrary`) study tabs |
| https://ewallt.github.io/claude-code-fun/theology/ | for anyone | Theology showcase hub (Good Samaritan, He Emptied Himself, Love Your Enemies, One Fire, Woman at the Well) |
| https://ewallt.github.io/claude-code-fun/artifacts/mark/ | for Mark | Mark's list page, three tabs: Guides (Claude basics, Enhanced Chat, Fiverr voice-over) and Theology (the same 20 pieces as the theology collection; when that list changes, update this tab too). Also a Better Than That tab, same as the theology collection's. Add `#theology` or `#better` to open on that tab |

## Individual pages

All are under `https://ewallt.github.io/claude-code-fun/artifacts/`. The last column is the claude.ai artifact the page was copied from.

| Path | Tag | Title and summary | Original artifact |
|---|---|---|---|
| significance-of-a-comma/ | for anyone | The Significance of a Comma: Luke 23:43 and "I tell you today" | 9123be7b-0e8c-422f-90d7-46f415b681eb |
| luke-23-43/ | for anyone | Luke 23:43 X Post: the comma question as one infographic | d37341ae-d393-4fc8-a1b1-cfec3cc76d32 |
| acts-4-28/ | for anyone | Acts 4:28 Reconsidered: not a settled verse | 649bcf6f-ca4c-41de-b411-42e49cbfaec7 |
| two-debts/ | for anyone | Two Debts: from the debt of sin to the debt of gratitude | 4f488d14-901f-4565-a09c-8c2f725b4aec |
| tonstad-paul-john/ | for anyone | Paul and John through Tonstad: two-tab thematic maps (Romans, Revelation) | built from ai-hub `resources/theology/tonstad-paul-john/tonstad-paul-john.xml` (rendering spec: presentation.md beside it) |
| another-bible-code/ | for anyone | Another Bible Code: God's wrath as withdrawal (M. M. Campbell) | f69fdf2a-fbc3-4394-bee9-3083a4e17696 |
| risk-of-failure/ | for anyone | The Risk of Failure: Ellen White on God taking a risk | c1e36b91-072e-4cdf-904b-ac1fde991ae2 |
| cross-perspectives/ | for anyone | Cross Perspectives: Aulén, Girard, Moltmann, Boyd, Maxwell | b814f949-49b2-4be5-b2ba-4ef5a98af4de |
| samaritan-two-tabs/ | for anyone | Samaritan Two Tabs: Luke 10 as a portrait of Christ | 208bf6b1-8e98-4277-8d84-8af1eff12fa8 |
| god-never-forces-faith/ | for anyone | God Never Forces Faith: series hub | d4fc3ae1-ff9d-44d5-8710-3b754511283d |
| african-revolutionary/ | for anyone | Series no. 1: Tertullian | dc8efcdc-ccf0-4bab-89ec-df0546128398 |
| reasonable-revolutionary/ | for anyone | Series no. 2: John Locke | cb739e43-09c8-4dfc-b0a5-b12d46b4bba4 |
| politics-of-the-lamb/ | for anyone | Series no. 3: John Howard Yoder | 2bf1a20e-037a-4767-997b-ef33918f86dd |
| cruciform-revolution/ | for anyone | Series no. 4: Greg Boyd | 0b4ff970-c8b6-4fa4-91c3-93858cb77e56 |
| four-voices/ | for anyone | Four Voices, One Conviction: the series in one collection | 442f91b3-70c0-4a30-99c1-f5f88ace5bca |
| better-than-that/ | for anyone | Better Than That: Adventist Foundation. Written for Adventists; kept in its own tab. Reader-facing sections only, not the drafting notes. The same text appears in full in the Better Than That tabs; after editing it, run `tools/inline_better.py` | 2be51ad0-a81c-4e9c-883d-eb94164f6e72 (Claude Doc) |

## For Mark

List page: https://ewallt.github.io/claude-code-fun/artifacts/mark/. Pages are under `https://ewallt.github.io/claude-code-fun/artifacts/`.

| Path | Tag | Title and summary | Original artifact |
|---|---|---|---|
| getting-comfortable-with-claude/ | for Mark | Getting Comfortable with Claude: a practical reference for Claude in a web browser | 96750000-7060-4218-add5-29b7a608c7d0 |
| enhanced-chat-starter/ | for Mark | Enhanced Chat Starter: the eight presentation patterns and the setup prompt | 42ef5e3f-761d-4985-941f-9a0c86744174 |
| first-fiverr-gig/ | for Mark | Your First Fiverr Gig: a guide to voice-over work on Fiverr | 2dd5822b-6669-4e3c-935b-04dade6f350d |

## For Tom

(None yet.)

## Maintenance notes (for whoever adds pages)

- Copy a hand-built artifact's `index.html` to `artifacts/<name>/index.html` on `gh-pages`.
- Change any `https://claude.ai/artifact/...` links inside it to the local copy (`../<name>/`), or they will fail on Tom's phone.
- Docs, Slides, Sheets and Whiteboard artifacts can't be copied directly; make a static snapshot.
- Add the page to the right collection page and to this file, with a tag.
