# Remote checks | verified lessons

## HiveFall reference pilot

Base d64349a173ca11f4fc93c7c459a785072553077b plus the staged worker. Cloud workspace, Python 3.12. Six original tests and four gate tests passed. These are reference checks only.

- A temporary copy with tactical pan yaw forced to zero failed the direction test. Keep rotated headings.
- A temporary copy with test_directions renamed out of discovery produced unittest OK for two remaining tests. The explicit required-name check returned exit 1. Keep the manifest independent of discovery.
- Neither experiment changed the tracked gameplay sources. No claim of hours saved or native playability. Use Actions run summaries for hosted outcomes.

## Parallel expansion

Workspace baseline 50f49f15 plus staged changes. All 19 checks passed. In separate temporary copies, the graphics suite rejected a ray range of one unit, the effects suite caught reversed stereo channels, and the replay suite caught a fixed 1/60 timestep. Keep the six update rates and the deliberately obstructed scene. A frame can fit mathematically and still be obstructed.
