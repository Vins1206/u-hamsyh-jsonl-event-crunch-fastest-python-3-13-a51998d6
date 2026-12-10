[![make.fun](https://make.fun/badge/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6.svg)](https://make.fun/bounty/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6)
[![rank](https://make.fun/badge/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6/Vins1206/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6/rank.svg)](https://make.fun/bounty/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6)
[![reward](https://make.fun/badge/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6/Vins1206/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6/reward.svg)](https://make.fun/bounty/u-hamsyh-jsonl-event-crunch-fastest-python-3-13-a51998d6)

# JSONL Event Crunch — Fastest Python 3.13 Parser

`main.py` rolls up newline-delimited JSON event records into one line per
service: `service,total_count,err_count,sum_ms,max_ms`, services in
lexicographic (character-code) order.

## How it runs (grading mode)

The grader runs `python3 -P -s main.py` with no arguments. The program reads
the only file in `/input` (`/input/<id>.in`) and writes its lines to
`/output/<id>.out`. Standard input is closed and standard output is not read
in grading, so the program uses the file channels.

Locally it also works the brief's way: a file path as the first argument, or
stdin when no argument is given, with the lines printed to stdout. Set
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` to point the file mode at other
directories for local testing.

## Format it handles

Each record is one line: a flat JSON object with exactly the keys `service`,
`status` and `ms`, each once, in any of the six key orders, no spaces.
`service` is 1–32 chars from `A-Za-z0-9._:/-`, `status` is `ok` or `err`,
`ms` is a plain decimal integer 0–1,000,000. Up to 200,000 records per test.

## How it is fast

Pure Python 3.13 standard library, no network, no `json` import. It reads the
whole input as bytes once, splits on newlines in C, and parses each record
with byte `find` calls (no per-line JSON decoding, no regex), aggregating into
a dict of `[count, err, sum, max]` lists. Output is built once and written
with a single write call. The parse loop runs inside a function so its
variables are fast locals, not module globals.

## Local timing (this VM, Python 3.12.3, CPU time median of 7 runs)

| input | program | do-nothing control |
| --- | --- | --- |
| synthetic 200,000 records, 9.3 MB | 227 ms | 26 ms |
| practice example, 12,000 records | 42 ms | 26 ms |

For comparison on the same 200k file: `json.loads` per line 837 ms,
whole-file JSON array 342 ms, regex finditer 326 ms. The entry is byte-exact
on all three kit examples (ex1 has no trailing LF in its reference; ex2 and
p1 do — the scorer treats a final LF as optional, and this program writes
one).

## Run it

```sh
python3 main.py events.jsonl
cat events.jsonl | python3 main.py
```
