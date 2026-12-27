# From patent to working machine

A skill for [Claude](https://claude.ai) that turns a historical patent, engineering drawing, or written description into a moving virtual model, and into films, **with every guess labeled**.

[![One turn of the crank of John Howe’s 1841 pin machine, with its eleven cams lighting up as each moves something](images/eleven-cams.gif)](https://claude.ai/artifact/MYb11SCXwtqJiuMsoydkDH)

*John Howe’s pin machine, reconstructed from US Patent 2,013 (1841). Click the picture to turn it yourself, or [explore the full 3D model](https://claude.ai/artifact/B4EZZ8rnJtcJoEseJLraWY).*

It’s meant for historians, curators, teachers, and collectors. You don’t need to know CAD, animation, or code.

> **Status: first draft.** The method grew out of five reconstructions, but the skill itself hasn’t yet been tried on a new patent. If you try it, please [say how it went](../../issues).

## Install it

1. Download **patent-to-working-machine.zip** from the [latest release](../../releases/latest). Don’t unzip it. (The green **Code** button downloads this whole repository, which Claude can’t install.)
2. Upload the ZIP to Claude as a skill. Claude’s help page [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) shows where. Code execution has to be turned on.
3. Start a new chat and attach a patent.

As with any skill, look through the files before you install it. It has a set of instructions and three short Python scripts, all in [this folder](patent-to-working-machine).

## Try it

Attach a patent and say one of these:

- “Can you make this move?”
- “Read this patent and the patents it cites. Make the parts list and tell me what’s missing.”
- “Chart one cycle, and mark what you inferred.”
- “Which parts are driven, and which are only timed?”
- “Show me the model beside Fig. 3 from the same angle.”
- “Make a short film of this in the style of a patent engraving.”

A hand tool with a few parts is a good first try. A whole machine takes many rounds of building and looking.

## What it does

- Reads the whole patent, and makes a parts list and a chart of one full cycle before building anything.
- Helps you choose between **3D Builds**, Claude’s tool for interactive models, and **Blender**, a free animation program.
- Labels each part’s shape as *documented, measured, inferred,* or *invented*, and its motion as *driven, set by ratio,* or *timed*.
- Checks that the machine really moves, and that a film of it isn’t frozen.
- Ends with what the building taught: what the patent left out, where text and drawings disagree, and what the machine’s operator had to do.

## What it can’t do

A model that runs shows that the *reconstruction* moves consistently. It doesn’t prove that the original looked like this or worked well, and it leaves out friction, wear, and strength unless those are calculated separately. In the pin machine, nearly half of the 105 pieces are inferred.

The models are for the screen, not for manufacturing. The skill declines firearms and other weapons.

## Where it came from

The method was worked out on these reconstructions:

| Machine | Source |
|---|---|
| John Howe’s pin machine | [US 2,013](https://patents.google.com/patent/US2013A/en) (1841) |
| Margaret Knight’s paper-bag machine | [US 220,925](https://patents.google.com/patent/US220925A/en) (1879) |
| Joseph Schlehr’s pliers | [US 1,051,921](https://patents.google.com/patent/US1051921A/en) (1913) |
| F. L. Olmsted Jr. and J. W. Baston’s pencil sharpener | [US 1,070,284](https://patents.google.com/patent/US1070284A/en) (1913) |
| Eli Whitney’s cotton gin | Whitney’s 1793 description and an 1823 print |

## Credits and license

By [Steven Lubar](https://stevenlubar.net), historian of technology, with Claude, which wrote the instructions and scripts from their work together.

Released under the [MIT License](LICENSE): use it, change it, and share it, but keep the copyright notice. This project isn’t affiliated with or endorsed by Anthropic.
