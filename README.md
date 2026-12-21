# Agent plugins

Skills and plugins for coding agents. One marketplace serves Claude Code, Codex and OpenCode.

| Plugin | Skills | What it does |
|---|---|---|
| [disk-cleanup](plugins/disk-cleanup/README.md) | `free-disk-space` | Finds what fills a Mac disk with a read-only survey, then gives a ranked cleanup plan with sizes, commands and risks. Deletes only the items you approve. |
| [herdr-extensions](plugins/herdr-extensions/README.md) | `herdr-new-task` | Starts a [Herdr](https://herdr.dev/) tab with an agent already primed on a task. Reads Linear or GitHub tickets, chat threads or a plain description. |
| [sound-packs](plugins/sound-packs/README.md) | `master-voice-clips` | Cuts and restores notification clips, preserves deliberate voice effects and compares edits by ear. |
| [summarizer](plugins/summarizer/README.md) | `clickbait-announce`, `genz-announce`, `brainrot-announce`, `roadman-announce`, `bunker-announce` | Turns shipped work into a Slack announcement in clickbait, Gen Z slang, meme brainrot, roadman (London) slang or bunker-mode panic style, built only from real commits, tickets and links. |

## Install

### Claude Code

```zsh
claude plugin marketplace add Geekfish/agent-plugins
claude plugin install disk-cleanup@geekfish
claude plugin install herdr-extensions@geekfish
claude plugin install sound-packs@geekfish
claude plugin install summarizer@geekfish
```

### Codex

```zsh
codex plugin marketplace add Geekfish/agent-plugins
codex plugin add disk-cleanup@geekfish
codex plugin add herdr-extensions@geekfish
codex plugin add sound-packs@geekfish
codex plugin add summarizer@geekfish
```

### OpenCode

OpenCode reads the catalog in `.opencode/marketplace.json` through a separate plugin manager. It needs its own install process.

## Layout

```text
.claude-plugin/marketplace.json   Claude Code catalog
.agents/plugins/marketplace.json  Codex catalog
.opencode/marketplace.json        OpenCode catalog
plugins/<plugin>/
  .claude-plugin/plugin.json      Claude Code manifest
  .codex-plugin/plugin.json       Codex manifest
  skills/<skill>/SKILL.md
```

When a plugin changes, bump the version in both of its manifests. Keep them equal. Claude Code and Codex only pick up a change after a version bump.
