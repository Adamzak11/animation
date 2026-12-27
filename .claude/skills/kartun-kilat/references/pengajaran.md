# Lessons from the first video

| Problem | Fix, already in the template unless noted |
|---|---|
| Two search results said AI caused the outage; the bank never did | Read the official notice itself. **Do this every time** |
| A flash washed out the whole frame and hid the lightning | Flash at .35 or less; the bolt must stay readable |
| Cards covered the kopiah | Higher camera target in card scenes (see layout) |
| Card empty for 4 s before the joke | `mula` hides it until needed |
| Props cut off, phone over a face | Check stills at 540 px before the storyboard |
| Red fringe around bright things | Glow uses brightness, not single colours |
| Babble sounded harsh | Softer voice model |
| Render estimate was 75 minutes | 864 px, 12 samples, one worker per core: about 30 minutes |
| Cheaper shadows (`BasicShadowMap`) left scratch marks | Do not use |
| Updating shadows every other sample saved nothing | Shading is the cost, not shadows |
| User asked if voices cost credits | Say early: voices and effects are free, only new music costs |

Regression check used when this skill was made: the bank film rebuilt on the template matched the original at 12 moments, pixel for pixel. Repeat that comparison after changing engine files.
