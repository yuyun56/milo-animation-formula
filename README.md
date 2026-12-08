# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/yuyun56/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/yuyun56/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A scene-locked formula for AI animation of Milo the Orange Cat and the
Rain Lantern: a verbatim character lock pasted into every prompt, a
template that chains each scene from the prior scene's last frame, a
concrete Midjourney + Kling 2.1 tool chain with fixed seeds and settings,
a continuous sound lock (rain, lantern hum, score, meow library), a
single-LUT teal-grey / 2700K look, and a five-scene application from the
rainy street to dawn. Any stripe, collar or eye drift is rejected and
rerun.

## Run

```sh
python3 main.py
```

This prints the entry text and writes it to `/output/entry.txt`
(falling back to `./output/entry.txt` when `/output` is not writable).

## Entry format

UTF-8 text, 1–1000 characters, not only white space: the locked formula
itself (character lock, prompt template, tools/settings, sound lock,
look, and scene-by-scene application).

## License

MIT
