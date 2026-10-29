# TRA Agents

Open-source release of **The Resonance Agency (TRA)**'s AI persona skill sets —
built for use with Claude/Hermes-style AI agent skill systems (any system that
reads a `SKILL.md` with YAML frontmatter + markdown instructions).

TRA runs its internal AI workforce as three named personas, each with a
profile (identity, voice, operating doctrine) and a set of hand-authored
skills that encode how that persona actually does its job. This repo is the
public, sanitized release of that system: no client data, no credentials, no
internal infrastructure — just the personas and the frameworks.

## The three personas

| Persona | Role | Domain |
|---|---|---|
| **Bella** | Chief Marketing Officer | Brand strategy, copywriting, carousel/content design systems, video editing direction |
| **Claire** | Chief Operating Officer | Software architecture, web/UX/UI, cybersecurity, deployment, QA |
| **Robin** | Head of Research, Intelligence & Customer Success | Competitor/market intelligence, video/content extraction, customer success frameworks |

Each persona has a distinct voice and personality, used consistently across
every skill under her name — the point isn't just task automation, it's a
consistent character the rest of the agency (and its clients) can rely on.

## Folder structure

```
tra-agents/
  bella/
    PROFILE.md       # Bella's identity, voice, competencies, skill index
    skills/           # Bella's own hand-authored skills (one subfolder per skill)
  claire/
    PROFILE.md
    skills/
  robin/
    PROFILE.md
    skills/
```

Each skill folder contains a `SKILL.md` (frontmatter + instructions) and, where
relevant, `references/` and `scripts/` subfolders. These are the actual skill
definitions TRA's agents run — not watered-down examples.

## What's deliberately NOT included

This release excludes:
- Vendored third-party skills/repos the personas use but didn't author (e.g.
  generic humanizers, video-editing toolchains, security/design skill packs
  cloned from GitHub). Those belong to their original authors/licenses.
- Any client names, prospect data, deal terms, or financial specifics.
- API keys, tokens, webhook URLs, or any other credentials.
- Persona reference images, voice preview audio, and character-bible
  documents (brand assets, not open-release material).

## How to use

Drop a persona's `PROFILE.md` and `skills/` folder into any AI agent system
that supports Claude-style skills (Claude Code, Hermes, or a compatible
agent runtime that reads `SKILL.md` frontmatter for skill discovery). The
`PROFILE.md` gives the agent its identity and a map of which skill handles
which kind of request; the skills themselves are self-contained instruction
sets the agent follows when invoked.

## About The Resonance Agency

The Resonance Agency (TRA) is a marketing and growth agency that builds its
internal operations — content, strategy, engineering, and research — around
a small team of named AI personas instead of generic automation. This repo
is TRA's contribution back to the AI agent skills ecosystem: the same
frameworks and persona architecture used internally, open for anyone building
their own AI team to fork, adapt, and extend.

## License

MIT — see [LICENSE](LICENSE). Persona names, voice, and TRA brand references
are shared as-is for anyone building on this; general goodwill appreciated
but not required.
