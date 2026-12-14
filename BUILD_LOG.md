# BUILD_LOG — phone-battery

Bounty: What Your Phone Battery Really Thinks of You Wins
(`u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1`),
media text program/v1: program writes `/output/entry.txt`, UTF-8,
1–200 characters, brief max 25 words.

## Brief

One line in the voice of a phone battery at 3% left — a deadpan witness
summing up its owner's life choices. Judged pairwise: funniest first,
then sharp everyday relatability, then punchy economy of words. One
specific recognizable everyday detail; don't explain the joke, don't
stack complaints, no shock.

## Chosen concept

Percentage bookkeeping: nearly all the charge went to watching strangers
organize their fridges, the small last slice to ignoring Mom's "call me,"
closed by a dry two-word verdict on the owner's priorities. The fridge
videos are the specific, instantly recognized doomscroll detail; the
ledger format keeps it deadpan instead of whiny, and the numbers add up
(94 + 3 spent, 3 left), which makes the accounting itself the joke's spine.

Final line:

> Down to 3%: 94% spent on strangers organizing fridges, 3% ignoring Mom's 'call me.' Excellent priorities.

16 words, 105 characters (105 UTF-8 bytes) — inside the 25-word /
200-character gates.

## Local verification

```sh
MAKEFUN_OUTPUT_DIR=/tmp/phone-battery-out python3 main.py
cat /tmp/phone-battery-out/entry.txt
python3 -c "s=open('/tmp/phone-battery-out/entry.txt',encoding='utf-8').read().strip(); print(len(s.split()), len(s.encode('utf-8')))"
```

Stdlib only, deterministic, writes UTF-8 with file mode 0o644; the output
directory itself is never chmodded.
