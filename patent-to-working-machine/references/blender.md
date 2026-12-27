# Building in Blender

Blender is driven by a Python script that builds the whole scene. Keep everything in the script, so that a change means editing a number and running it again.

`scripts/blender_engraving.py` is a working starter: a flat part, a round part, a wheel that follows by ratio, engraving shading, outlines, and rendering. Copy it and replace its outlines.

## Running it

- **On the person’s Mac:** `/Applications/Blender.app/Contents/MacOS/Blender --python script.py`. They can press the space bar to play it.
- **In Claude’s workspace, with no Blender installed:** `pip install bpy`. Each release needs one exact version of Python (for example, bpy 5.3.1 needs 3.13 and 5.0.1 needs 3.11), so check, and make a virtual environment with that version.
- Give the person the `.blend` file, the script, and any image or font that it loads, together in one folder.

## Tracing

1. Render the patent sheet at 400 dpi or better and crop the figure.
2. Choose an origin that means something, such as the main pivot, and measure outlines from it in page units. Convert to Blender units with one number.
3. The front view gives shapes. Side and plan views give depth. Measure both.
4. Lay the finished part over the figure from the same angle before going on.

Most parts are made in one of two ways: an outline pushed into depth, or a profile spun around an axis. Cut holes and slots by subtracting one solid from another.

## Motion

- Set positions at particular frames (*keyframes*); Blender fills in between.
- When one part drives another, calculate the follower’s position from the driver’s on **every** frame. Two sets of keyframes that only agree at the ends will drift apart in the middle.
- Attach parts to what carries them (*parenting*), so the crank, clamp and paper go around with the drum.
- Nothing here prevents a collision. Look at close-ups through the whole motion, and label these motions as timed or set by ratio.

## The engraving look

- Cream paper, near-black ink, and **one** accent color, kept for the part to watch.
- No lamps. Shading is ruled lines that thicken on the side away from an imagined light at the upper left, as engravers did it.
- Outlines come from Freestyle, Blender’s tool for inking edges. Restrict it to the machine’s own collection, or it will outline the captions.
- A camera with no perspective (*orthographic*) matches how patent drawings are made.
- Open on the patent figure itself and fade into the model from the same angle. It shows at once where the model came from.

## Rendering

- Render a few stills at the busiest moments first and look at them at full size. A label sitting on top of the crank is easy to fix now.
- Skip the frames where nothing moves; copy the last one.
- Two copies running side by side, one thread each, finished sooner than one copy using both processors.
- A 42-second vertical film took about two hours in Claude’s workspace. Say so before starting.
