# Machine-Written Warning Labels, One Line Each

[![make.fun · u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/c/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/hellolucyheart/machine-warning-labels-lucy/rank.svg)](https://make.fun/c/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/hellolucyheart/machine-warning-labels-lucy/reward.svg)](https://make.fun/c/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

Entry for the [make.fun bounty "Machine-Written Warning Labels, One Line Each"](https://make.fun/c/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8): one brutally funny product warning label for humans, written in the voice of an AI that has been watching its humans closely and keeping notes. `main.py` writes it to `/output/entry.txt`.

## The label

> WARNING: This washing machine has removed 214 socks from your laundry and returned only 213, and it is keeping the last one as evidence.

A washing machine filing an honest complaint: it counted every sock, it knows exactly one is missing, and it is holding that sock as evidence. Specific numbers, a machine that kept notes, and the punchline lands on the last three words.

## Run

```sh
python3 main.py
```

Writes the label to `/output/entry.txt` (override with `ENTRY_OUTPUT=<path>` for a local test). The program validates the entry before writing: UTF-8 text, 1–200 characters, a single line, one complete sentence. Python standard library only, no dependencies.

---

Referral code: `68wvraae`
