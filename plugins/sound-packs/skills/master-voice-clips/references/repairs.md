# Targeted repairs

These starting points worked on short notification clips. Adjust by ear. Change one variable per comparison.

## Endings

- **Abrupt consonant:** Extend the source window by 20–80 ms. Start the fade after the consonant releases. Compare with the previous cut. For a continuous hum, try a longer fade of 0.3–0.8 s.
- **More noise with every extension:** Check for overlapping dialogue. If the speaker repeats the same word cleanly, borrow just the release from that repetition. Align matching sounds, not word timestamps. Crossfade over a stable vowel before the interference. Try 30–50 ms. Check for a doubled syllable, a volume bump or a change of pitch.
- **Example:** The second “Exterminate!” overlapped another sound. A longer tail exposed more of it. Blending in the first shout’s final T kept both performances and let the second end naturally. Record both source intervals and the crossfade in the build.

## Voice and background

| What the listener hears | First comparison | If it persists |
|---|---|---|
| Bubbles or watery consonants | Bypass spectral denoising. Check for a second pass in per-clip filters. | Compare the mix and separated track. Blend a little time-aligned original back in, initially 18 dB below the voice. Listen for returning music. |
| Coarse metallic voice | Reduce any presence boost near 3 kHz. Keep intentional modulation. | Compare compression off, then try a slower attack around 20 ms and a gentler 2:1 ratio. |
| Sudden level jump | Measure 400 ms windows across the phrase. | Draw a smooth gain ramp around the jump. Soften only the harsh phrase if needed. |
| Entire line too quiet | Raise the target by about 1 LU with the same source and filters. | Check whether the limiter cancels the increase. Recheck the encoded peak. |
| Room echo | Compare a partial blend of weighted prediction error (WPE) dereverberation. Include surrounding audio for estimation. | Reduce the blend if the voice loses body. |
| Choir under stereo speech | Find sustained tones in a gap and confirm them under speech. Try narrow cuts. | If the voice is centred and the choir is wider, attenuate side-heavy frequency regions before mono conversion. Stronger suppression can thin the voice. |
| Muffled voice | Compare another recording of the same take. | Try broad EQ changes within ±3 dB against a clear reference. Boosting absent frequencies cannot restore lost detail. |

For music-heavy scenes, compare Demucs and BS-RoFormer on a short excerpt with about three seconds of context on both sides. Cache by recording, window, model and settings. Keep the same offset, sample rate and frame alignment on rebuild. Even a one-sample shift can change adaptive filters. Align delayed model output before mixing it with the original.

## Export and verification

Use floating-point intermediates. Apply fades and phrase repairs before measuring loudness. For short effects and speech, a useful starting point is −16 LUFS integrated and a −3 dB limiter ceiling before MP3 encoding.

1. Measure integrated loudness. For a silent or very short clip without a finite measurement, stop automatic gain adjustment. Check the cut and compare manually.
2. Apply fixed gain in dB equal to target minus measured loudness. Limit peaks with oversampling. For 44.1 kHz audio, one FFmpeg filter chain is `aresample=176400,alimiter=limit=0.7079:attack=2:release=60:level=disabled:latency=1,aresample=44100`. Disabling automatic gain preserves headroom.
3. Encode once. Measure the decoded output, for example with `ffmpeg -hide_banner -i clip.mp3 -af ebur128=peak=true -f null -`. Compare the summary with the target. Lossy encoding can raise peaks. Check the final consonant again after limiting.
4. If a rebuild differs, check source hashes, separation windows, sample offsets, filter order, latency compensation and encoder versions. Keep the approved file while investigating.
