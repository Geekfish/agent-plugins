---
name: master-voice-clips
description: Cut, level and A/B test voice clips for notification sound packs like peon-ping. Repair abrupt endings, music bleed and bubbly voices while preserving deliberate effects.
---

# Master voice clips

Treat the performance as the reference. A robotic buzz, a rasp or a long vowel may be the reason the user picked the line.

## Establish the baseline

1. Identify the source recordings, target lines, event categories and playback constraints. Inspect the existing build and manifest first. Ask for missing audio or an example of the problem if needed.
2. Respect the requested phase. For research only, give source IDs, candidate times, evidence and uncertainties. Stop before downloading media. Popularity helps choose a line. Compare recordings of that line separately for clarity and isolation.
3. For edits, keep the current files and settings as A. Work in a separate directory. Use FFmpeg and ffprobe or equivalent local tools. Report missing tools instead of silently changing global settings.
4. Pick a few user-approved references and contrasting problem clips. Include a short reply, a shout and a line with music when available. Test these before processing a whole pack.

## Find where the sound changes

Compare the original mix, isolated voice, filtered audio and decoded export at similar volume. Find the first stage where the defect appears. If you cannot listen, label hypotheses and let the user judge previews.

- **Cut points:** Use captions and transcription to locate the line. Inspect 20–50 ms level windows and a spectrogram around both ends. A dip can fall between syllables. Speech recognition often invents words on processed shouts.
- **Music:** Keep a clean original when possible. Compare voice separation against the mix. A separator can remove the mechanical part of a voice or keep a choir as speech. Bypass separation for standalone effects.
- **Tone:** Compare like phrases. A high spectral cutoff may indicate hiss. A low one may reflect a vowel. Neither measures clarity. Quiet frames inside continuous speech do not measure background noise.
- **Level:** Compare whole clips and individual phrases. Equal integrated loudness can hide a sudden jump. Measure true peaks after encoding. A peak above 0 dBTP indicates playback risk, not proof of audible distortion.

For a specific defect or an export recipe, read [Targeted repairs](references/repairs.md). Try the smallest relevant change first. Render each candidate from lossless audio, never from the previous MP3.

## Let the listener choose

1. Present A and B for each affected line. Name the change and the trade-off. Match playback loudness for tone comparisons. Preserve the actual level difference for volume tests.
2. For a batch, offer a local listening page with replay, stop, reference clips and copyable notes. Include the exact line and category. Use a distinct filename per round. Test playback and note capture before handoff.
3. Wait for choices before replacing approved clips. Keep A on a tie. Apply choices per clip. A winning treatment on one line is not a pack-wide preset. If neither works, try a cleaner take or propose dropping the line. Only explore new performances if requested.
4. Review the assembled pack at normal notification volume, grouped by event. Keep separate notes for each use of a shared clip. Removing one assignment must not delete another.

## Make the result reproducible

- Record source ID, start and end in source seconds, fades, processing order, model versions and per-clip settings. Keep source audio, isolated tracks and approved masters separate. Preserve prior versions until the user agrees to cleanup.
- Rebuild in a temporary directory. Check decoded duration, channel count, audible signal, loudness, true peak and target format. Verify category references and checksums against the selected files. For peon-ping, validate `openpeon.json` against the current CESP schema.
- Compare the rebuild with the approved masters before replacing files. Investigate mismatches. Distinguish a cached rebuild from fresh separation. Report changes, saved locations, measured checks and anything still awaiting a listen. Installation and publication require separate requests.
