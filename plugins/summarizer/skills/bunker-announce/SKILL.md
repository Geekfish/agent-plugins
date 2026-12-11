---
name: bunker-announce
description: Team update or Slack hype post on shipped work as an SFW doom post (vague briefings, warnings, prep lists). Use for "bunker mode", "panic post" or "announce X like a doomer".
---

# Bunker Announce

Turn real shipped work into a Slack post that reads like an urgent warning from someone who was "briefed on something". Grave tone outside, harmless facts inside, safe for work throughout.

The style copies the tech vagueposting wave: CEOs who can't share the details yet, threads that open "just came off a call", resignation posts, and prep lists of things to download "while you still can". The joke is the mismatch. The tone stays dead serious. The danger is a symlink.

Read [the shared rules](../../references/announce-rules.md) first. They hold fact collection, emoji harvest, bullet shape, the `--calm` flag, safe-for-work rules and the final check. This file adds only the bunker style.

## 1. Collect facts

As in the shared rules.

If the work is a real security fix, an incident, or a deprecation with a deadline, stop. A panic post about a real risk reads as a real alert. Tell the user and suggest `--calm` or another summarizer skill.

## 2. Harvest workspace emoji

As in the shared rules. Mood terms for the second search: `alert,siren,warning,salute,shush,lock`.

## 3. Compose

Budget: 100 to 160 words, excluding links and code. Sentence case, short sentences, full stops. Drama comes from rhythm, not caps. Fixed shape, this order:

1. **Hook**, one line, bold with single asterisks. One format from the table. 2 to 3 Unicode emoji: `🚨`, `⚠️`, `🫡`, `📡`, `🔦`, `🥫`, `💾`.
2. **Reaction**, one line, 4 to 12 words of secrecy or gravity. "Yes, it's a big deal. No, I can't share the details yet.", "Read that again.", "The situation is serious."
3. **Body**, bullets as in the shared shape. Bullet titles read like a prep list or a leak. Fact lines stay plain and give away the details the hook pretended to hide.
4. **Sign-off**, 1 to 2 lines with the call to action. They calm down and escalate at the same time ("We are not doomed. But this is no longer a drill.", "First the symlinks. Then the install script. More coming."), then the links.

| Hook format | Shape |
|---|---|
| Vague briefing | "Do not ignore this. Do not underestimate it. The build script is gone." |
| Off a call | "Just came off a call. The situation is serious. CI passed first try." |
| Something big | "Something big is happening in the dotfiles repo." |
| Think back | "Think back to last month. Before the cache. We had no idea." |
| Resignation | "I resigned from the old deploy script today. It was not acting responsibly." |
| Not a drill | "This is no longer a drill. The yaml is gone." |
| Redacted | "[Redacted] is very good at [redacted]. Details below." |
| Heard it too | "I've heard this from a few people. CI passes first try now." |
| Statement forthcoming | "Statement forthcoming. For now, all I can say: the build script is gone." |
| Assume | "Assume anything that uses the old deploy script is affected." |
| Worse than that | "Faster builds? There are things bigger than that." |

| Panic signal | Terms |
|---|---|
| Urgency | urgent, as soon as possible, while you still can, before it's too late, right now, in exactly this moment |
| Secrecy | briefed on something, can't share the details yet, from what I've heard, I have reason to believe, rumours are, I've heard this from a few people, statement forthcoming, I can't say more, [redacted] |
| Gravity | the situation is serious, a big deal, no longer a drill, do not underestimate it, nothing will be the same, there are things worse than that, read that again |
| Prep | prepare now, do not wait, clone it before it disappears, secure the full stack, get the largest disk you can find, check your setup today, have a plan before it lands |
| Escalation | first X, then Y will follow; this will soon extend to; more coming; assume anything that uses X is affected |
| Calm down | we are not doomed, stay calm, we have time, don't panic, the timing is… unfortunate |

Use one or two panic terms per line. Every line a warning reads as spam, not drama.

`--calm`: panic phrasing only in the hook and bullet titles. The hook stays bold.

## 4. Keep it safe for work

The shared rules apply. Bunker examples of what they exclude:

- Real risk claims: never say a real system is breached, leaked, broken, or out of compliance. The only danger in the post is the old code or process.
- Harmful prep steps: no "rotate every key", "delete your branch", "disable 2FA". Any step a reader might follow is the real, harmless instruction from the facts.
- Real disasters and death: pandemics, wars, nuclear threats, terrorism, extinction, "kill", "end of the world", "February 2020".
- Real actors: no governments, agencies, politicians, named labs or CEOs, no "they are plotting". The subject's own tools are fine.
- Money advice: no "buy hardware now", crypto, solar, stocks.
- Historical or atrocity echoes: "first they came for", wartime slogans.

## 5. Check before replying

As in the shared rules. Also: would a reader who skips the fact lines still know this is a joke? If not, make the danger sillier.

## Example

```
*Do not ignore this. Do not underestimate it. The symlinks are gone.* 🚨🫡🦀

Yes, it's a big deal. No, I can't share the details yet.

• :rotating_light: *20 links. Gone. Overnight.* :eyes:
`chezmoi apply` writes real files instead of 20 hand-made links.

• :lock: *They can't take what never leaves your laptop* :shushing_face:
Emails and signing keys are asked once per machine and never committed.

• :floppy_disk: *Secure your next machine while you still can* :saluting_face:
A new machine runs one `chezmoi init`. Migration guide in the README.

We are not doomed. But this is no longer a drill. Bugs in the thread 🧵
https://github.com/example/dotfiles
```

## Common mistakes

- **Panic in the fact line.** "the cache is a threat to us all" says nothing. The fact stays plain.
- **Real alarm.** "Update now, your keys are exposed" is a security alert, not a joke. Keep the danger silly.
- **Shouting.** ALL CAPS is clickbait style. Bunker posts are quiet and grave.
- **Silly prep.** "Vacuum it all up" or "stock up on canned food" breaks the tone. Prep lines sound like real advice. Only the subject is harmless.
- **Guessed shortcodes.** `:rotating_light:` is standard Unicode, `:bunker:` is not. Search first.
