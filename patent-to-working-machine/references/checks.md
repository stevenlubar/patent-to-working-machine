# Checks before calling it working

Copy this list for each machine, and report the ones that fail.

- [ ] It runs several full cycles and every part returns to where it began, except tables that step and wheels with odd ratios.
- [ ] No parts collide or come apart, tested **through the whole cycle** and not only at rest.
- [ ] Each follower stays on its cam, including during the spring’s return.
- [ ] Each lever can reach the whole stroke that it is supposed to cause.
- [ ] Every cam the inventor drew has been laid over the model’s.
- [ ] Gear directions and ratios agree with the text, or the difference is noted.
- [ ] The workpiece is always held, fed or carried by something.
- [ ] The sequence matches the patent’s own account, stage by stage.
- [ ] Model and patent figure match, side by side from the same angle.
- [ ] Everything claimed as new is present and can be seen.
- [ ] Working surfaces look like what they are: a file has fine teeth, not a gear’s.
- [ ] Every part has a shape label and a motion label, and the totals are counted.
- [ ] The person has watched it run and handled it.

## Mistakes behind these checks

| What happened | Do this instead |
|---|---|
| Parts moved on a timetable, and the cams that should have driven them came later, over several rounds | Build the driven skeleton first |
| A bolt slid farther than its lever could push it, and the two parted | Check every stroke against its cause |
| Pins ran slightly ahead of the chucks holding them | Attach the work to its holder |
| Grinding wheels looked like gears | Check the inventor’s words and period practice for each working surface |
| A cam was worked out backward although the inventor had drawn it flat-on; the model ran smoothly and was wrong | Trace what was drawn, and calculate only what is missing |
| A guide that the third claim depended on was left out | Walk through the claims, pointing at each part |
| Two sheets showed different drives, noticed only after the film was finished | Compare the sheets at the start |
| An application drawing turned up in an archive after the first film | Search the archives before modeling |
| Overlap was tested only with the machine at rest | Test through the full cycle |
| A film showed a frozen machine while the voice described it working | Run `check_video.py` on every moving shot |

These came from models of Howe’s 1841 pin machine (US 2,013), Knight’s 1879 paper-bag machine (US 220,925), Schlehr’s 1913 pliers (US 1,051,921), Olmsted and Baston’s 1913 pencil sharpener (US 1,070,284), and Whitney’s cotton gin. The order of work grew out of those projects; it wasn’t followed in full from the start on all of them.
