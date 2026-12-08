# One Sentence to Grow AgentQuest

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/HALCYON1803/one-sentence-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/HALCYON1803/one-sentence-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty on make.fun.

## The idea

A minted badge should decay unless its holder brings in a brand-new checker — so every badge becomes a recruitment channel: new invitees mint their first badge and check in, and holders check in daily to slow the fade. That is the whole loop, in one sentence:

> Give every minted badge a 7-day glow that fades one notch each day without a check-in, and let only a first-time check-in from a friend you invite restore a faded notch, so keeping your badge means bringing a new checker in every week.

## How it runs

`main.py` writes that single sentence to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). No network, no dependencies, no secrets.

```sh
python3 main.py
cat /output/entry.txt
```
