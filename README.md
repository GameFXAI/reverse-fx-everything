# Reverse FX Everything

**One Codex skill for turning footage into playable 3D effects.** Give Soulfist VFX a clip you can use and a target project. It guides Codex through measuring the camera, building the cast, comparing consecutive frames and testing the same effect after moving and aiming.

[See the beam and dome examples](https://gamefx.ai/kits/reverse-fx-everything/) · [Read the skill](soulfist-vfx/SKILL.md) · [Study the technique](soulfist-vfx/references/meridian.md)

## Install

Paste this into Codex.

```text
Use $skill-installer to install https://github.com/GameFXAI/reverse-fx-everything/tree/main/soulfist-vfx
```

Or copy the entire [soulfist-vfx](soulfist-vfx) folder into `~/.codex/skills/` (Windows uses `%USERPROFILE%\.codex\skills\`). Restart Codex to pick up the skill. For the frame-sheet helper install Python 3.10+ and run `python -m pip install numpy opencv-python` in your project environment.

## Try your first cast

Attach a short clip with a clear windup, impact and aftermath. Open the project where the effect should run and ask Codex to do the following.

```text
Use $soulfist-vfx on the first complete cast in the attached clip. Work in this project's engine. If the project is empty, make a standalone Three.js scene. Match the original camera and timing first. Show me synchronized reference and render frames. Then let me walk, aim, cast with Q and orbit the same effect. Keep ground hits in world space. Include the run command, comparison and remaining misses.
```

The skill includes a [frame-sheet tool](soulfist-vfx/references/sheets.md). Use it to compare the same contact at full speed and frame by frame. Check for silhouette, timing and depth errors before increasing glow. Keep the original video out of the playable scene.

This package contains the workflow and tools only. Bring your own footage and any models you need. A single shot leaves depth and hidden surfaces uncertain. Verify results against the visible angle and test other angles separately. No exact-match guarantee.

## License

MIT. This license covers the files in this repository. It grants no rights to third-party footage, games or assets.
