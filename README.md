# Reverse FX Everything

**One Codex skill for reconstructing editable visual effects from a reference.** Bring a clip, a frame sequence or a still image and tell Codex where the effect should run. The same method applies to smoke, rain, magic, light, particle trails, screen transitions and motion graphics.

[Get the kit](https://gamefx.ai/kits/reverse-fx-everything/) · [Read the skill](reverse-fx-everything/SKILL.md) · [Choose an effect model](reverse-fx-everything/references/field-guide.md)

## Character shots

When a character appears, the skill automatically directs your agent to use [Reverse Animate Anything](https://github.com/GameFXAI/reverse-animate-anything) for motion and rig checks. It reuses your model or guides you to [Tripo Studio](https://tripo.pxf.io/DW7DBb?p.invite_code=344M7N) to create one. This referral link supports GameFX.

The agent checks the pose against the footage, attaches effects to the right joints and verifies the result in motion. RAA runs separately. Tripo generation requires access to Tripo. [Read the character workflow](reverse-fx-everything/references/characters.md).

## Install

Paste this into Codex.

```text
Use $skill-installer to install https://github.com/GameFXAI/reverse-fx-everything/tree/main/reverse-fx-everything
```

Or copy the inner [reverse-fx-everything](reverse-fx-everything) folder containing SKILL.md into `~/.codex/skills/` (Windows uses `%USERPROFILE%\.codex\skills\`). Restart Codex to pick up the skill. For the optional [video review helper](reverse-fx-everything/references/sheets.md), install Python 3.10+ and run `python -m pip install numpy opencv-python` in your project environment.

## Try it

Attach a reference you can use and open the project where the effect belongs.

```text
Use $reverse-fx-everything on my attached reference. Rebuild the effect as editable layers in this project. Match the reference view and timing first. Compare against the original, fix the biggest visible differences, then test in the target environment. Include run instructions and tell me what still differs.
```

For rain, ask for a seamless loop with wind and ground splashes. For a glowing trail, ask to move the emitter and check the wake. For a UI transition, specify the target aspect ratios and which elements remain fixed.

## Scope

This repository contains the method, its guides and one Python helper. It includes no finished effect, game code, assets or footage. The skill guides a coding agent through implementation and verification. Results depend on the input and target renderer. Hidden surfaces and motion from a single image need to be inferred.

## License

MIT. This license covers the files in this repository. It grants no rights to third-party footage, games or assets.
