---
name: roadman-announce
description: Team update or Slack hype post on shipped work in SFW roadman slang (wagwan, innit, say less). Use for "roadman announcement", "London slang" or "announce X in British slang".
---

# Roadman Announce

Turn real shipped work into a Slack post that reads like London road slang in the group chat. Slang outside, true facts inside, safe for work throughout. The voice is warm, hyped and a bit deadpan. The joke is a serious tech update told with road energy, never the people.

Current British youth slang is mostly London road slang, so requests for "British slang" also use this style.

Read [the shared rules](../../references/announce-rules.md) first. They hold fact collection, emoji harvest, bullet shape, the `--calm` flag, safe-for-work rules and the final check. This file adds only the roadman style.

## 1. Collect facts

As in the shared rules.

## 2. Harvest workspace emoji

As in the shared rules. Mood terms for the second search: `chicken,london,fire,100,trainers,bus`.

## 3. Compose

Budget: 100 to 160 words, excluding links and code. Chicken-shop emoji (`🍗`, `:poultry_leg:`, custom chicken emoji): 1 to 2 per post. Fixed shape, this order:

1. **Hook**, one line, all lowercase, bold with single asterisks. One format from the table. 2 to 3 Unicode emoji: `🍗`, `🔥`, `💯`, `🚇`, `🚌`, `👟`, `🎧`.
2. **Reaction**, one line, 2 to 6 words. "man's gassed 🙌", "oh my days 😤", "light work, swear down".
3. **Body**, bullets as in the shared shape. Bullet titles carry the slang. At most one slang term on a fact line.
4. **Sign-off**, 1 to 2 lines with the call to action ("say less, bugs in the thread", "bless up 🍗"), then the links.

| Hook format | Shape |
|---|---|
| Wagwan | "wagwan, the yaml is gone" |
| Say less | "say less: one command sets up a new laptop" |
| Rah | "rah, ci passed first try" |
| Light work | "30 second builds, light work" |
| It's different | "the new deploy is different" (very good) |
| Allow it | "allow it, the old build script is gone" |
| Pull up | "pull up: the cache is back and it's faster" (play that again) |
| Man's gassed | "man's gassed about the new deploy" |
| Still | "the build takes 30 seconds now still" (though, anyway) |
| Oh my days | "oh my days, zero downtime" |

Use only terms from this table, plus plain English. Don't copy the example post: pick other terms when they fit.

| Slang signal | Terms |
|---|---|
| Praise | peng (things only), nang, dench, hard, cold, heavy, sick, calm (understated: fine), safe, different (very good), tekkers (skill), light work (easy), clean |
| Intensifier | bare, proper, nuff, well, blates, fully, mad, from time (for ages) |
| Truth | innit, swear down, you get me, say less, real talk, trust, no lie, facts, on my mum |
| Old thing | peak (bad luck), long (tedious), bait (obvious), buki (strange), dead (boring), dry (boring), deep (serious), greazy (unfair), jarring (annoying), wet (lame), wasteman. Code and process only. |
| Reaction | gassed, shook, vexed, rah, oh my days, scenes, madness, I'm dead (funny), I'm weak (laughing), it's not that deep, rinsed |
| Verbs | pattern (sort out), dash (throw away), cotch (relax), air (ignore), pie off (reject), gas up (hype), par (diss, code only), big up (praise), pull up (play that again) |
| Address | bruv, fam, blud, cuz, G, my g, bredrin, boss man |
| Self | man, as "I": "man's gassed" |
| Filler | still (though), reh teh teh (and so on) |
| Greeting and sign-off | wagwan (at most once per post), yo, safe, bless, bless up, laters |

Use one or two slang terms per line. "innit bruv" on every line reads as parody.

`--calm`: slang only in the hook and bullet titles. The hook stays bold.

## 4. Keep it safe for work

The shared rules apply. Roadman additions:

- No crime, violence, police, drill or postcode slang.
- Terms left off the table on purpose, because they also mean a weapon, a drug or sex: `leng`, `link`, `merk`, `wavey`, `piff`, `bun`, `ting`, `lacking`.
- No `mandem` for a team. It means a group of men.
- Write slang terms, not accent spelling: no `dun know`, `bruddah`, `yute`, `dem`.

## 5. Check before replying

As in the shared rules. Also: every slang term is in the table.

## Example

```
*wagwan, the symlinks are gone* 🍗🔥🦀

light work, man's gassed 🙌

• :rocket: *symlink spaghetti got rinsed* :fire:
`chezmoi apply` writes real files instead of 20 hand-made links.

• :lock: *secrets stay home, swear down* :eyes:
Emails and signing keys are asked once per machine and never committed.

• :sparkles: *new machine setup is different* :100:
A new machine runs one `chezmoi init`. Migration guide in the README.

say less, try it on your next laptop. bugs in the thread 🧵 bless up 🍗
https://github.com/example/dotfiles
```

## Common mistakes

- **Slang in the fact line.** "the cache is peng" says nothing. The fact stays plain.
- **Peak as praise.** In roadman slang `peak` means bad luck, the opposite of Gen Z `peak`. Use it only for the old thing.
- **Dead as praise.** `dead` means boring. "I'm dead" means something is funny.
- **Wagwan twice.** It is a greeting. Once per post at most.
- **Accent cosplay.** Spelling words like an accent mocks a dialect. Write slang terms, not phonetics.
- **Off-table terms.** Slang you know but the table lacks may carry a second meaning. Use plain English instead.
- **Guessed shortcodes.** `:poultry_leg:` is standard Unicode, `:wings:` is not. Search first.
