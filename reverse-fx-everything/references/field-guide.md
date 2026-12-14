# Choosing a model for an effect

Choose the smallest set of independently timed layers that can explain the reference. These are starting points. Use only the cases that apply.

| Visible behavior | Model to test | Measurement that can disprove it |
| --- | --- | --- |
| A trail curves behind its moving origin | Sweep a ribbon or tube along stored positions, fading by age | Turn sharply and compare the old path, taper and twist |
| Sparks separate, fall and bounce | Emit seeded particles with initial velocity, drag, gravity and collision | Track apex, first contact, rebound and landing spread |
| Smoke rolls around a moving obstacle | Advect density and temperature through a field, or layer animated volumes | Track drift, expanding edges, holes and occlusion |
| Fire brightens nearby surfaces | Separate hot core, cooler exterior, embers and incident light | Compare exposure on a nearby neutral patch with the flame hidden |
| A fluid splits and pools | Animate a surface or signed distance field and detach ballistic drops | Compare spread, breakup, wet edge and drying time |
| Weather continues while the camera moves | Distribute particles in depth with a consistent world wind | Pan and look for parallax, gaps and particles sliding on the floor |
| A graphic reveals another layer | Animate a mask, path, displacement or distance field in composition space | Compare edge profile, easing, anchor and transparency at multiple sizes |
| A lens pulse crosses the frame | Project the event origin, then displace samples over time | Compare displacement on a stationary feature and the return to rest |

## Continuous motion and loops

Measure the time for a recognizable feature to cross two landmarks. Use several tracks to estimate drift independently of expansion. For a seamless period P, emit particles before time zero and evaluate age modulo P with stable seeds. Compare the last-to-first frame difference with ordinary adjacent frames. Check for synchronized respawns, visible tiling and an empty first frame.

## Single images and flat graphics

Measure normalized feature positions, layer order, contour width, palette and opacity relative to a known background. If a matte is ambiguous, test variants against dark and light backgrounds. Keep motion controls editable and disclose inferred timing. In a responsive transition, choose whether each radius scales with the short edge, long edge or diagonal. Check portrait, landscape and intermediate sizes.

## Worked example for a spatial effect

Consider a 60 fps study of a beam and a falling orb. The numbers below are example measurements, never defaults for other effects.

## Record before building

Pick a complete take. Record the source time base, inclusive first and last frames, contact, camera cuts and intended output resolution. Use the same input frame on every retry. Start an event table.

| Phase | Evidence to collect | First implementation |
| --- | --- | --- |
| Windup | Hand, feet, weapon or emitter, initial glow | Animate the emitter socket and body pose |
| Release | Tip position, base width, first light on the floor | Sweep a spine from the socket to the measured tip |
| Contact | First stop, floor intersection, brief flash | Snapshot the origin and launch a separate shock front |
| Peak | Core, gaps, silhouette, rim and shadow edge | Fit the shell and bright bands separately |
| Aftermath | Decay, debris landings, lingering stain | Keep landed particles fixed while the caster leaves |

Use local time (source frame minus first frame) divided by fps. Give secondary impacts their own start times. Retain the full attack as one playable command. A repeated attack shares its emitter code, with placement, timing and handedness supplied by the new take.

## Separate camera and cast

Fit camera intrinsics and pose from stationary landmarks. Check two unused floor details through the entire pan. If they slide, correct the camera before moving any emitter. Convert a measured point to a ray through the calibrated lens. Intersect the ray with a plane at the estimated height of the point. In a Y-up scene use the following construction.

```text
distance = (height - eye.y) / ray.y
point = eye + distance * ray
```

Reject near-horizontal rays and intersections behind the eye. Height is inferred unless the recording supplies depth. A moving hand, a projectile and a landed pool require different transforms. At release store the origin and horizontal aim. Normalize the projected aim vector, falling back to the last valid heading at zero range. Transform local right, up and forward offsets with that stored basis. Freeze the hit point at contact, including when a later cast interrupts the current one. The viewing camera may orbit without changing those positions.

## Beam study

Measure both sides of the beam perpendicular to its spine. In the example we used 25 cross sections. For each, store distances to the white core, colored sheath and diffuse wake over time. Preserve asymmetry and taper. Track the moving head separately from sheath noise. Animate the head along arc length and advect core noise faster than the outer gas.

Start with a neutral volume. Clip rays against scene depth and integrate front to back. For each segment of length ds and density rho, use transmittance exp(-rho * ds). Add the visible fraction of local radiance, update accumulated transmittance and stop once it becomes negligible. The example used 22 samples per ray and 40 fitted local lights. Choose sampling density from the thinnest visible band and profile the result.

The original fixed shot used some camera-aligned light and screen-space pressure distortion. For free orbit, build the beam in cast space. Project its shock center into the current view only for the lens pass. If the beam collapses edge-on, check its cross section before adding bloom.

## Dome study

In the example, contact occurred at source frame 1354. Review frames 1324 through 1383 for the transition, then inspect the full decay. Fit separate curves for falling orb height, expanding inner blast, outer shock radius and ground ring. Intersect rays with the outer sphere and subtract the inner interval to form a hollow shell. Clip the result against the floor and actor depth. Keep the interior opening visible. The example integrated the gas with 18 samples.

Emit curved lightning and ash on distinct clocks. Give debris an initial velocity, integrate gravity and solve for its first floor contact. Once it lands, keep the mark at that point. Animate cooling independently of camera movement. Delay the pressure wave relative to contact only if the clip shows that delay.

## Verify the handoff

Render fixed-step comparisons with a seeded clock and the same camera. Seek forward and backward to contact and compare the results. At release, impact, peak and decay record position error in pixels, timing error in frames, core and rim widths, and the strongest visible miss. Measure effects on the same registered region across candidates. Exclude unrelated HUD and character changes when evaluating particles.

Walk away, aim in opposite directions, cast, rotate during impact and interrupt on the next hit. Compare the stored emission basis and floor coordinates before and after the camera moves. Deliver the playable build and synchronized comparison together. Describe where the inferred side view is uncertain.
