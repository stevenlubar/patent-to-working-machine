# Making a film

Settle the model first. Every later change makes the film out of date.

## Plan

Write a short table before drawing anything: time, what is on screen, what is said, what moves, and the source. Show it to the person. Decide:

- **Shape:** 16:9 for YouTube and talks; 9:16 for Instagram, 20 to 45 seconds, with captions because many people watch without sound.
- **Voice:** the person’s own, a generated voice, or captions only. Ask which. If the voice is generated, say so when delivering, and offer to replace it with theirs.
- **Pictures:** which ones they have the right to use.

A dependable order: the patent drawing, the drawing turning into the machine, one piece traveling through it, one mechanism close up, what was claimed as new, what is guessed.

Don’t keep everything moving. Stills with one thing pointed out are easier to follow. But a shot *about* motion must move, and the voice must not describe an action that the picture doesn’t show.

## Filming a 3D Builds model

1. **Export the posed machine at many points in the cycle**, every 4° or 5° of the crank, with both ends. In the version of the tool used for this skill the option was `--pose … --built FILE.json`. Another option, `--places`, ignored the pose and always returned the machine at rest, and a whole film was made of a machine that never moved. Check the current `--help`.
2. **Run `scripts/poses.py` on those files.** It lists which parts move, which never do, and which hop. Compare that list with the parts list before drawing a single frame.
3. **Place parts between exported positions with `place()` from the same script.** It turns each part about its own axis. Blending the matrices, or turning about the drawing’s origin, makes fast parts swerve off their shafts and back between positions, although every exported position is right. Quick strokes, such as a cutter’s, need positions closer together.
4. Draw the frames with any renderer that takes shapes and placements. Both three.js in a headless browser and a small line-drawing program worked. Loading the exported shapes into Blender should also work, but hasn’t been tried here.

Several slow turns of the main shaft may be needed to carry one piece through the machine. Say so in the film, or it looks like one turn.

## Rendering

- One encoded file per scene, all with the same size, rate and settings, then joined without re-encoding. Changing one scene then means rendering one scene.
- Draw stills at full size first. Check that each label points to the right part.

## Check before sending

- `python3 scripts/check_video.py film.mp4 --from 72 --to 117` for every shot that should move. It reports frozen stretches and jumps. Add `--strip 81.5` to save twelve consecutive frames, and look at them: single stills hide jitter.
- Check every cut and join, and that sound and picture are the same length.
- Transcribe the finished sound and compare it with the script. Generated voices stumble on names, dates and part numbers.
- Compare each spoken claim with the patent again.
- Say whether it was watched playing or only checked in frames.

## Sending it out

- Give the person the film, a short description that says what is reconstructed and what is guessed, alt text, and sources.
- Upload and post only when asked. Videos embed most easily from YouTube or a similar service; link to an interactive model with a clickable picture.
- A public page needs the same labels as the film. Viewers believe moving machines.
