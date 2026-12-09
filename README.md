# Daniel 7: The Vision of the Four Beasts

A 3-minute animated retelling of Daniel chapter 7, the four beasts (Babylon, Persia and Media, Greece, Rome) and the coming of the King Moshiach. I directed it and built it end to end with AI tools, running everything locally where I could.

**Watch it:** [Download the video (release v1, 175 MB MP4)](https://github.com/123Meir770/daniel-7-four-beasts/releases/tag/v1)

![The lion of Babylon](stills/c03_lion.jpg)

## How it was made

1. **Script and narration.** The script (`script.txt`) was written with AI help and voiced (`tts.py`, `tts2.py`) with [Kokoro TTS](https://github.com/hexgrad/kokoro), a free local text-to-speech model, using the British narrator voice `bm_george`.
2. **Pictures.** AI-generated keyframes (a few are in `keyframes/`) were animated into short clips with Grok Imagine image-to-video.
3. **Timing.** Each clip is stretched or trimmed to fit its line of narration (`render_segs.py`).
4. **Music and sound.** The score is synthesized in Python with NumPy and SciPy, no samples: a dark D-minor drone for the beasts, a bright pad for the heavenly court, and a golden D-major finale (`audio_build.py`). The voice gets light effects and everything is mixed to about -14 LUFS.
5. **Assembly.** `assemble.py` builds one ffmpeg filter graph that crossfades the clips, adds Cinzel title cards for each kingdom, and fades in and out.

Final output is 1080p H.264, about 3 minutes 9 seconds.

## Stills

| | | |
|---|---|---|
| ![](stills/c01_shore.jpg) | ![](stills/c05_bear.jpg) | ![](stills/c06_leopard.jpg) |
| ![](stills/c07_fourth.jpg) | ![](stills/c10_thrones.jpg) | ![](stills/c13_dawn.jpg) |

## Notes

The video clips and audio stems aren't in this repo because of their size, so the scripts are here to show the pipeline rather than to run as-is. Tools used: Kokoro TTS, Grok Imagine, Python (NumPy, SciPy, soundfile), ffmpeg.
