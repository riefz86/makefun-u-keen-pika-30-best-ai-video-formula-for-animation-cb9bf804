import os

# Repeatable AI animation formula: lock character (sheet + seed 42 +
# reference image), lock sound (one voice, one rain/piano bed), lock look
# (9:16 storybook, fixed motion), applied scene by scene to Milo's story.
ENTRY = "FORMULA — Milo the Orange Cat and the Rain Lantern. CHARACTER SHEET (paste verbatim in every prompt): Milo, small orange tabby, big green eyes, blue knitted scarf. Seed 42 locked; Milo_ref.png carried into every scene. TEMPLATE: '[sheet], [action], [setting], soft watercolor storybook, warm rim light, 9:16, 24fps, slow camera drift'. CHAIN: Midjourney stills → Runway Gen-3 motion → ElevenLabs voice Milo_V1 (one warm meow) → CapCut assemble. SETTINGS: 1080x1920, style preset storybook-soft, motion 4/10, denoise 0.35. SOUND: rain loop -18dB, gentle piano in C major, same meow voice only. SCENES: 1) Milo walks alone through gentle rain, lantern unlit. 2) Lantern glows warm gold, rain turns to sparkles. 3) Milo shares the light with friends under one big umbrella. CONSISTENCY: each scene starts from the previous scene's last frame, same sheet, seed and voice; check stills before motion; never re-roll the character, only the action."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
