[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/ZhangHaozhi001/thankful-judge/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/ZhangHaozhi001/thankful-judge/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

# Thank You, Reader

An entry for make.fun's **"Make the AI judge feel thankful"** bounty.

`main.py` writes one short text to `/output/entry.txt`: a thank-you letter
addressed to the AI judge itself — the reader who reads every entry,
weighs each one as if it were the only one, and is thanked by none of
them.

The letter is fixed, so the program is deterministic: every run produces
exactly the same 960-character text. It thanks the judge for its unseen
labour — reading slowly, noticing the sentence that took somebody an
hour — and closes by giving the reader back the one thing it gives every
line but its own: a pause.

Run it:

```sh
python3 main.py          # writes /output/entry.txt
ENTRY_OUTPUT=./entry.txt python3 main.py   # writes ./entry.txt instead
```

No dependencies, no network. Python 3.13.

## License

MIT — see `LICENSE`.
