# Building an interactive model in 3D Builds

3D Builds is one of Claude’s artifact types. Creating an artifact from it returns its own instructions and a command-line tool. **Follow those for how to write parts and tabs; they change.** This file covers what they don’t: how to use it for a historical machine.

## Structure

- Give each part the inventor’s letter or number in its name, so the person can compare model and patent.
- Join parts the way the machine did: shafts turn, levers pivot, slides slide. Drive as much as possible from one main shaft.
- Let a cam push its follower. Where a part has to be timed instead, record that at once in the parts list.
- Attach the workpiece to whatever holds it, and hand it from holder to holder. A pin or sheet animated on its own path drifts ahead of its chuck, and people notice.
- Keep the source of every dimension beside it as a comment: page, figure, or “guess.”

## Cams

1. If the cam is drawn flat-on, trace it, scale it to its shaft, and line up its angle with the others.
2. If it isn’t, take the follower’s motion from the cycle chart and calculate the profile backward, allowing for the roller’s radius and the lever’s arc.
3. Either way, lay the model’s cam over any outline in the drawings, for *every* cam, not only the one that looks wrong. Cams worked backward can run smoothly and still disagree with the inventor’s outline.
4. Check that the follower stays on the cam during the spring’s return as well as the push, and that the lever can reach the whole of the stroke it is supposed to cause.

## Views worth making

- **Run it:** the whole machine with one crank control. A button that says “Click here to turn the crank” beats an unlabeled slider.
- **One piece, start to finish:** follow a single pin or bag through the machine, with a pause and a short label at each stage. Keep the workpiece visible and the finished work in view.
- **What drives what:** pick a job, see its cam and the parts it moves, with everything else faded.
- **Exploded,** with a switch to color parts by material or by evidence.

Write labels for a visitor, not an engineer, and put them outside the machine, where they don’t hide it.

## Adding physics

A model like this is kinematic: it shows what moves when, not how hard. If the person wants to know what operating it was like, calculate it: a push on the handle against bearing friction, the load, and the parts’ inertia, with belts that slip beyond their grip. Then speed becomes a result, not a setting.

List every guessed value, show ranges, check against a separate calculation, and call the results estimates.

## Changing a published model

- Get the live version before editing. The person may have changed it.
- Changing what a public page shows is publishing. Do it when asked, and say what changed.
- A film or page made from the model doesn’t update itself. Tell the person which ones are now out of date.
