# STRATEGY — One Line, No Mercy: Roast Your Codebase

## The chosen entry (176 characters)

> The test suite has 12 tests, 9 are skipped, 2 fail on a clean checkout, and the one that passes checks that True is True — CI is green because nothing is actually being tested.

## Why it wins under the judge's criteria

1. **Specific, recognisable mess (criterion 1, most important).** Every developer has
   opened a repo whose test suite is a Potemkin village: skipped tests, tests that
   fail on a fresh checkout, and a token assertion that proves nothing. The numbers
   (12 / 9 / 2 / 1) make it concrete instead of a generic "your tests suck".
2. **The joke lands on first read (criterion 2).** The line escalates — skipped,
   failing, then the last surviving test asserting `True is True` — and the em-dash
   turn reframes the whole setup: "CI is green because nothing is actually being
   tested." The punchline is a sharp reversal of what "green CI" is supposed to mean.
3. **A real, specific flaw (criterion 3).** It names the exact failure mode — a test
   suite that exists only to display a green badge — so the honesty stings and rings
   true to anyone who has trusted a green build and been burned.
4. **Every word working (criterion 4).** One sentence, 176 characters, no filler, no
   second sentence, no setup the reader must decode. Each clause adds a new fact;
   nothing repeats.
5. **Reads cleanly (criterion 5).** Plain phrasing, one controlled em-dash as the
   turn, no jargon beyond what any developer knows.

## Candidates drafted and rejected

- **A (192 chars) — REJECTED, over the gate.** "The README says 'just run npm
  install', but the repo ships a .env.example with 47 variables, no defaults, and
  a Dockerfile that builds Node 14 — the only thing that runs here is your
  patience." Specific and funny, but 192 characters fails the 1–180 gate outright,
  and the punchline ("runs your patience") is a generic wordplay that does not sting.
- **B (179 chars) — REJECTED, familiar trope.** "utils.py is 4,000 lines long, has a
  function called do_stuff_final_FINAL_v2(), and still imports a module deleted in
  2021 — this codebase isn't legacy, it's an archaeological dig." Strong specifics,
  but "archaeological dig" is a well-worn comparison; the turn is predictable and
  the joke lands softer than the chosen line's reversal.
- **C (169 chars) — REJECTED, weaker punchline.** "Every fix starts with 'don't
  touch that file, nobody knows what it does' — the scariest line in the repo is a
  comment reading 'TODO: fix this before launch', dated 2019." Very recognisable,
  but the humour rests almost entirely on the 2019 date; it describes the mess
  without turning it into a joke as sharply as the chosen entry does.

The chosen line beats all three on criterion 2 (the sharpest turn) while matching
or beating them on specificity, and it is the only one whose every clause is both
a joke beat and a true criticism.
