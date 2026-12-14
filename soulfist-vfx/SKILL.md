---
name: soulfist-vfx
description: Rebuild a spell or attack from supplied footage as playable 3D VFX using the Soulfist workflow. Use for frame-by-frame reference matching, fixing flat or washed-out spells, or preserving effect quality between a staged shot and free orbit.
---

# Soulfist VFX

Treat one cast as a shot with a moving camera, actor performance, distinct physical events and an aftermath. Work one attack at a time through the user's list. Keep the best existing implementation available as a control. For a worked beam, pressure wave and dome, read [the Soulfist field notes](references/meridian.md). Work with the footage and engine supplied in the current project.

## Start with the shot

- Watch the whole take at speed. Establish what the viewer follows, what moves relative to the stage, and what makes the attack recognizable in silhouette. Check source frame rate, dimensions, cuts and inclusive frame range. Keep original source indices alongside local time and offsets from contact.
- Review every frame of the selected take in order when matching frame by frame. Use [the sheet utility](references/sheets.md) for a video or an existing capture array. Inspect native crops around transitions and ambiguous shapes. A grid at reduced size helps find events. Confirm small details in full resolution.
- Write a compact event table in the project notes with source frame, local frame, anchor, direction, dimensions, phase and visual evidence. Mark inferred depth, hidden poses, uncertain correspondences and cut boundaries. Distinguish charge, first visible release, contact, maximum extent, collapse and residual motion. Keep separate peaks for repeated strikes.
- Register the camera from stationary features outside the effect. Check the floor projection against withheld landmarks. Separate camera travel, actor root motion and emitter movement. Track feet, hand or implement, target, impact and shadows. Confirm which figure casts before fitting trajectories.

## Build the shape and motion

1. Block the cast under the fitted camera. Match poses, occlusion, direction, apparent scale and timing with bloom and broad fill lights off. Test the windup, contact and recovery from the side. If the signature shape vanishes, fix its geometry before grading.
2. Choose measurements for this specific effect. For a jet, measure core and sheath widths independently at successive cross sections, then track the tip and wake. For an orb, fit the center, radius, descent, floor contact, inner blast, expanding shell and ground ring separately. For orbiting figures, track each silhouette, phase, elevation, wing beat, facing and order of overlap. Follow identities across frames. Restrict interpolation to plausible gaps within the same shot.
3. Build dedicated emitters and motion functions for those measured features. Share low-level math and renderer infrastructure. An arbitrary collection of radial bursts cannot stand in for a tracked shape. Use geometry for opaque forms, trails for moving points and depth-clipped volumes for transparent gas or shells. Integrate colored emission and extinction along each visible ray. Give debris, smoke, lingering energy and floor response independent lifetimes.
4. Evaluate deterministic curves from fractional source time with stable seeds. Scrubbing to the same frame from either direction must restore the same scene. Separate preview playback from fixed-step comparison. Do not play the source clip, captured effect sprites or reprojected attack frames as the live effect.
5. Keep the authored cast in a local coordinate system. Transform its origin, heading and target for player input. Share the actual emitter code, depth, timing and lighting across scripted and free cameras where the take is the same. Explicitly document any different takes. Test after walking and rotating, with off-axis and near/far targets. Verify intended world locks as the caster moves.

## Light and review

- Compare unlit silhouette, shaded volume, local light, floor response and final composite separately. Fit light to the remaining difference after geometry. Watch for double counting from inferred light fields, material emission, post exposure and bloom. Keep fine filaments sharp and reserve white for the source's white regions. Check how much of the action crop is near-white, the colored rim, shadow contrast, and the negative space inside the effect. Keep changes local to a cast unless other casts demonstrate the same fault.
- Compare synchronized source, previous build and candidate at identical scale and framing. Inspect first/last frames, event boundaries, peaks, troughs, worst frames and intervals around them at normal and slow speed. Test a rotated and a low view as geometry checks. Preserve the controls and test actual manual casts. Confirm the served build matches the measured build.
- Measure event timing, spatial errors, motion direction and active-region color alongside whole-frame similarity. Record crop, resolution, camera, metric definition and scope. High brightness correlation can coexist with missing objects or reversed flow. If a number improves while the silhouette gets worse, identify what the metric missed and fix the render. Never count an unobserved angle as a reference match.
- Keep a durable per-cast record of evidence, implementations, tests, remaining discrepancies and next unresolved event. Address visible failures before broadening a change. Report measured results, any requested threshold still unmet, and what actually renders live. A single view leaves hidden geometry uncertain.
