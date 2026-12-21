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

With OpenCode v2, add the catalogues you want to your project's `opencode.jsonc`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": [
    "https://geekfish.github.io/agent-plugins/skills/summarizer/"
  ]
}
```

The other catalogue directories are `disk-cleanup/`, `herdr-extensions/` and `sound-packs/` under the same `skills/` URL. For a personal selection, use an untracked `.opencode/opencode.jsonc` in the project instead.

The catalogues publish from `main` once GitHub Pages is enabled with **GitHub Actions** as the source. Skill versions change automatically when published files change. Run `/reload` to refresh an open OpenCode session.

## Layout

```text
.claude-plugin/marketplace.json   Claude Code catalog
.agents/plugins/marketplace.json  Codex catalog
.opencode/marketplace.json        Source manifest for the OpenCode catalogues
plugins/<plugin>/
  .claude-plugin/plugin.json      Claude Code manifest
  .codex-plugin/plugin.json       Codex manifest
  skills/<skill>/SKILL.md
```

When a plugin changes, bump the version in both of its manifests. Keep them equal. Claude Code and Codex only pick up a change after a version bump.
