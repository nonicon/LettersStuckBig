# Letters Stuck Big

[![make.fun](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/c/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/nonicon/LettersStuckBig/rank.svg)](https://make.fun/c/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/nonicon/LettersStuckBig/reward.svg)](https://make.fun/c/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

A one-line entry for the make.fun competition "Mom Just Learned to Text: The
One-Liner": the funniest text a mom sends right after learning to text, in at
most 120 characters.

## The line

> I'M NOT YELLING, THE LETTERS ARE STUCK BIG. GRANDMA'S SURPRISE PARTY IS SATURDAY. WAIT, GRANDMA IS IN THIS CHAT. MOM

The joke layers three first-text fumbles into 116 characters: accidental all
caps that Mom explains as letters stuck big, a surprise party announced to
the family group chat, and the late realization that Grandma is in that very
chat, capped with a deadpan sign-off as if the panic were a letter.

## How it runs

`main.py` is standard-library-only Python. It clears the contents of the
output directory (`OUTPUT_DIR`, defaulting to `/output`) without removing
the directory itself, then writes the line to `entry.txt` as UTF-8 text.

```bash
OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
