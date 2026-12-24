# Game feel, readability and accessibility

Combine [SWINK], [HODENT] and [ACCESS]. Specify the target sensation with a concrete behavior. A precise tool stops on release, a heavy object accelerates slowly but acknowledges input immediately. Separate physical response, camera, contact cue and animation. In a turn-based game inspect selection, preview, commitment and visible consequence.

## Instrument a single action

Capture physical device and input mode, event timestamp, next simulation step, presentation submission and first visible response. Label clock sources. A JavaScript timestamp to requestAnimationFrame estimates only part of end-to-end delay. Use synchronized capture for input-to-photon claims. Report sample size, median, upper tail, stalls and target hardware. Derive a frame budget from target frequency (1000 / Hz milliseconds). Averages can hide missed frames.

## Tune by symptom

| Symptom | Isolate | Experiment | Regression |
|---|---|---|---|
| Sluggish movement | Input queue vs acceleration | Show immediate anticipation before velocity ramps | Tap, hold, reverse, release and lose focus |
| Overshoot | Braking vs camera lag | Lock camera and compare stop distance | Repeat at 30, 60 and 120 Hz |
| Missed jumps | Ground contact vs sampled input | Test a short buffered command and ground grace separately | No extra midair jump or action on resume |
| Confusing collision | Visible shape vs hit area | Overlay contact bounds and normals in debug | Grazing, corners, high speed and mirrored approach |
| Double purchase | Cue latency vs duplicate delivery | Show pending state and gate by command ID | Rapid touch, keyboard repeat and reconnect |
| Invisible turn result | Feedback hierarchy | Highlight changed entity and show a readable history | Replay, reduced motion and muted output |

For a fixed step h with acceleration a, bound speed per tick, then update position consistently. Compare equal simulated time under variable render intervals. Choose maximum catch-up work and disclose behavior after a long pause. For continuous collisions use swept tests if a body can cross a thin obstacle in a step. Keep camera shake, interpolation and particles outside the authoritative state.

## Accessibility acceptance

Make all essential cues redundant across text, shape, position and optionally sound. Preserve remapping, captions, readable contrast and independent motion controls. Test keyboard-only, touch without hover, zoom, reduced motion, narrow screens, left-handed layout where relevant and an actual assistive path for critical tasks. Provide accessible equivalents for canvas state and actions. Verify focus restoration after dialogs and error announcements. Let players review timed instructions or pause where speed is unrelated to the competency.

Check a novice can distinguish selected, actionable, pending, succeeded and failed without a tutorial. Remove polish and compare outcome comprehension. Restore effects one at a time if they add information or reinforce contact. Never carry a cue exclusively through vibration, sound or a color shift.
