# Animated opener and closers

Every clip comes in two sizes, 24 fps, H.264, no audio:

- `mp4/`: 1920x1080
- `mp4-3840x2160/`: 4K. Text, bar, glow and labels are drawn at full 4K. The NAS photo is upscaled about 2x,
  because the only clean product shot (`refs/01-idx6011-pro-front.jpg`) is 1000 px wide.

| Clip | Length | What it shows | Use |
|---|---|---|---|
| `open-title.mp4` | 4.5 s | The backdrop fades up and the NAS rises in. Three grey labels pop up around it: "TV · proof?", "Laptop · proof?", "Sofa · proof?". Each flips to a green check ("photo + receipt", "serial + receipt"), the labels are pulled into the NAS with a green pulse, then the bar, "Homeproof" and "Your home, proven." land. Holds from 3.6 s. | Title before a video. For the promo, starting on the leak (hook first) is stronger; this suits the Round 2 demo or a YouTube upload. |
| `close-full.mp4` | 6.0 s | The same build with checked labels from the start, then the full end-card text (description and byline). Holds from 4.1 s. | Hard cut after the last clip. The last frame matches `../../overlays/end-card-full.png`. |
| `close-overlay.webm` | 4.0 s, transparent (VP9 alpha) | A dark shade fades in from the left, then the text sequence. No NAS: the footage supplies it. | Over the NAS hold of clip 6 in the promo (row C, from 0:56.0). The last frame matches `../../overlays/end-card-overlay.png`. |
| `close-overlay.mp4` | 4.0 s | The same, on black. | For editors that cannot read alpha WebM; use a Screen or Add blend. |

The card parts come from `python tools/closer_layers.py`, which draws them at 3840x2160 into `layers/` using the same
layout as `tools/overlays.py`. Change wording there, then re-render:

```
PLAYWRIGHT_FROM=D:/Projects/Kiroween/grimsheet node ~/.claude/skills/hackathon-packager/scripts/animate.cjs docs/video/opener-closer/animated/anim.html --out docs/video/opener-closer/animated/mp4 --fps 24 --webm
PLAYWRIGHT_FROM=D:/Projects/Kiroween/grimsheet node ~/.claude/skills/hackathon-packager/scripts/animate.cjs docs/video/opener-closer/animated/anim.html --out docs/video/opener-closer/animated/mp4-3840x2160 --fps 24 --webm --scale 2
```
