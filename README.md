# The Funniest Thing Your Phone Would Say

[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/rohmanaskng69/funniest-thing-phone-would-say/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/rohmanaskng69/funniest-thing-phone-would-say/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Entry for the [make.fun bounty](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef): if your phone could talk, what is the funniest thing it would say?

## The line

> "I've been at 1% for forty minutes. At this point I'm just doing it to spite you."

The joke is a single clear idea: a phone battery that refuses to die is
not a miracle of engineering, it is a grudge. The voice is the phone's
own — battery percentage, not a human complaint — and the closing turn
("to spite you") reframes survival as petty revenge. It is short,
repeatable, and it survives a second read because everyone has watched
that 1% hang on far longer than physics allows. The phone is talking
back; the owner is not talking about the phone.

## How it was chosen

Fifteen candidate lines were drafted from one voice card: an exhausted,
overworked phone that silently judges its owner's 3am scrolls, snoozed
alarms, and mistyped passwords. They were tested head-to-head with a
local LLM judge in swapped-position duels. The champion won all six
judge calls — it beat the storage line in the semifinal (margins 2 and
3) and the hostage line in the final (margin 3 in both orders).

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library, is fully deterministic,
validates that the line is 1–200 characters, and writes it to
`/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
