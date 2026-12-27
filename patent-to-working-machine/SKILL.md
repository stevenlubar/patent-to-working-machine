---
name: patent-to-working-machine
description: Turn a historical patent, engineering drawing or written description of a machine or tool into a moving virtual model, and into films, with every guess labeled. Use it whenever someone wants to animate a patent, bring an old machine to life, reconstruct a machine from drawings, build a working or interactive 3D model of a historical invention, see how a patented mechanism moved, or make a video of one, even if they only attach a patent PDF and ask “can you make this move?” Covers reading the patent, choosing between Blender and Claude’s 3D Builds, cams and timing, checking the motion, and making films. Not for patent searches, legal questions, drafting new patents, or weapons.
---

# From patent to working machine

A patent explains what each part does far better than it explains how big the part is. So recover the motion first, then the parts that cause it, and the appearance last. The result is an argument about how a machine worked, and it is only as good as its account of what was known and what was guessed.

The person is often a historian, curator, teacher or collector. They know the period and the object. They may not know CAD, code or animation, so use plain words and don’t ask them to choose between technical options without saying what each would give them.

## What to read when

| File | Read it when |
|---|---|
| `references/evidence.md` | Always, before modeling: sources, the parts list, the cycle chart, the labels |
| `references/3d-builds.md` | Building an interactive model |
| `references/blender.md` | Building in Blender |
| `references/films.md` | Making a film from either kind of model |
| `references/checks.md` | Before calling anything “working” |

## Choose what to make

Ask what the person wants at the end. That decides the tool.

| They want | Use |
|---|---|
| Something people can turn, open up and explore, in a browser | 3D Builds |
| A machine with many linked parts, cams or gears | 3D Builds |
| A short film in the look of an engraving, or full control of light and camera | Blender |
| One tool or one mechanism, a handful of parts | Blender is enough, and quicker |
| Both a model and a film | 3D Builds first, then film that model |
| To know how hard it was to crank, or what wore out | Neither alone: add calculated physics, and call the results estimates |

**3D Builds** is an artifact type in Claude. The machine’s parts are joined, so a cam can really push a lever, overlaps can be tested, and the result has a link to share. It gives less control over how a picture looks.

**Blender** is a free animation program, driven by a Python script. It can look like anything, and it runs on the person’s own computer. But parts move because the script tells them to. Nothing stops a lever from passing through a cam, so a wrong machine can look perfectly convincing.

If 3D Builds isn’t offered in this session, use Blender and say what is lost. Recommend one route and give the reason in a sentence.

## Order of work

1. **Decide which version the model represents:** the patent as drawn, the inventor’s patent model, or the machine as used in a factory. These differ, and mixing them produces a machine that never existed. The person decides.
2. **Read the whole patent, from the page images.** Text read by machine is for searching only; it garbles letters and fractions. Read the claims as well as the description. Read the patents it cites.
3. **Gather everything else before modeling:** photographs from several sides, one known dimension, the application file, letters. One archive drawing found late can mean rebuilding.
4. **Make a parts list and a chart of one full cycle.** Show both to the person. A mistake caught here costs minutes.
5. **Set the scale.** Look for one in the text first.
6. **Build the riskiest mechanism alone, in plain shapes.** If it can’t work, find out now.
7. **Build the moving skeleton:** shafts, pivots, levers, slides.
8. **Trace every cam and outline that the inventor drew.** Calculate only what is missing, working backward from the motion the part must have.
9. **Add the material being worked:** wire, paper, thread. Something must hold it at every moment.
10. **Add the frame, castings and finish.**
11. **Run the checks, then have the person watch it run.** Repeat. They catch things that no test does.
12. **Add labels, an exploded view and explanations. Make films last,** because every change to the model makes the film out of date.

Steps 1 to 6 are where the history is. It is tempting to skip ahead to something that looks finished; a handsome machine that moves on a timetable then has to be rebuilt from the inside.

## Two labels for every part

Keep shape and motion separate. A part can be well documented in shape and still move only because we told it to.

- **Shape:** documented, measured, inferred, or invented.
- **Motion:** driven, set by ratio, or timed.

`references/evidence.md` defines them. Never describe a timed motion as mechanical, and give the exceptions without being asked: “Ten of the eleven cams push their levers; the cutter moves on a timer.”

Ordinary overclaims to avoid: “accurate,” “proves it worked,” “exactly as built.” A model that runs shows that the reconstruction moves consistently. It says nothing about friction, wear, strength or real materials unless those were calculated.

## Working with the person

- Lead with what they will see, not with how it was made.
- Ask them which version to show when sources conflict. Make small choices yourself and list them.
- When they say something looks wrong, go back to the patent before defending the model. In the projects behind this skill, that instinct was usually right.
- If they ask whether a part is in the drawings, check the drawings again before answering. Say “I added that” plainly when it is so.
- Cite the page, sheet or figure for each claim about the machine.
- Say what was checked, what wasn’t, and what was checked only in still pictures.
- Tell them how to ask for the next step in words they can type.

## Finish with what the building taught

Offer a short account of what the reconstruction showed. It is often the most interesting result for a historian. Keep what running the machine reveals about the *patent* apart from mistakes in *our* model.

- What did the patent leave out, and would a skilled mechanic of the time have needed it?
- Where do the text and the drawings disagree, or one sheet with another?
- What did the inventor claim as new, and what is passed off as “usual”?
- What did the machine’s tender have to do? Where did they stand, and what did they feed, watch and clear?
- How far is this from the machine that was built and used?

## Limits

- Don’t use this for firearms, ammunition, explosives or other weapons, whatever their age. Say so and stop.
- Patents’ own text and drawings are generally free to use in the United States, but check for a notice on recent ones. Museum photographs, factory photographs and articles may not be. Ask before putting one in a film or a public page.
- A model made for the screen isn’t ready to manufacture or 3D print.
