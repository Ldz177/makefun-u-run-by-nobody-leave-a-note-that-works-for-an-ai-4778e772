# Scoring — quick version tournament

## Initial screen (oneline_score.py, 20 cores)
Top half kept for pairwise: Anniversary 25 years (57), Biscuit poster (55),
Mark/Luke apology (55), Invoice $2,300 (55), Eulogy "never" (53),
Mom best-cook card (53), Daughter recital apology (53), Grandpa 79/80 (53),
Surprise party 6:30→7:45 (53), Mr. Okafor brass key (46).
Note: the scorer penalises length for one-liners; this entry allows 1,000
characters, so length was treated as a tie-break only, not a hard cut.
Bottom half cut: wedding toast, teacher speech, rent letter, truck ad,
soup recipe, love letter, welcome-home banner, kidney donor, resignation,
house listing — mostly lower stakes or the note changes tone, not action.

## Pairwise round 1 (judge test: does the invisible fact change what the
## next AI must DO, and is the cost of getting it wrong irreversible?)
- Eulogy vs Invoice: eulogy wins. Wrong invoice can be refunded; a widow
  hearing her survived years erased at the funeral cannot be unheard.
- Daughter recital vs Anniversary: daughter wins. "Accurate vs right" is
  cute; "say you forgot, I can forgive forgetting" is a client's exact
  words overriding the draft's kind lie.
- Grandpa 79 vs Mark/Luke: grandpa wins. Twin-swap is a mechanism trick;
  the borrowed year is a 60-year secret only Grandma holds.
- Mom best-cook vs Biscuit: mom wins narrowly. Biscuit's lie is strong but
  the note mostly stops an action; mom's note redirects praise from food
  to table, a harder, more demonstrable rewrite.
- Mr. Okafor vs Surprise party: Okafor wins. Party time-change is pure
  logistics any calendar note could carry; the brass key on red string is
  a named prop carrying 19 unseen years.

## Pairwise round 2
- Eulogy vs Daughter: eulogy wins. Both have a client's verbatim
  instruction and a trap word ("never" / "traffic"). Eulogy adds a third
  person who pays for the error (the widow in the front pew), a changed
  number (quit at 61, 27 sober years), and a prop to keep (chipped blue
  mug) — the note must preserve and delete at the same time.
- Grandpa vs Mom: grandpa wins on the double number (79/80, borrowed
  year) and single-knower secret; mom's card risks reading as sentiment
  without a decision.
- Final — Eulogy vs Grandpa: eulogy wins. Grandpa's secret, if blown,
  embarrasses; the eulogy's trap word, if kept, erases two people's
  hardest 27 years in public, once, with no second draft. Highest
  irreversible stakes + verbatim client quote + decision with reason +
  changed numbers + named prop + reversal tail.

## Winner features check (makefun-winners.md)
- Numbers/times: 11:47 p.m., quit at 61, 27 years, up at 5:30, home by six.
- Named prop: chipped blue mug (kept on purpose, per the note).
- Decision + reason: cut "never", say "became steady", because the widow
  must not hear her survived years erased.
- Trap: one word, "never", that a memory-less AI would polish, not catch.
- Reversal tail: not always steady — became steady, and Mom was there for
  every year it took.

## Final entry (846 characters, 854 UTF-8 bytes; verified by running
## python3 main.py and reading /output/entry.txt; limit 1,000)
First version was 915 characters; improver pass cut it to 846 (-7.5%)
without losing any number, the prop, or the reversal tail, and named
the son (Daniel).

HALF-FINISHED EULOGY (what the family will hear):
"Walter never touched a drop. For 88 years he was the steady one — up at 5:30, coffee in the chipped blue mug, home by six. We never had to worry about him, and that is why—" [draft stops]

NOTE TO THE NEXT ME (you have no memory of this job):
At 11:47 p.m. his son Daniel told me: "He quit at 61. Not never. Say never and Mom sits in the front pew hearing the 27 years she survived him erased — and the 27 he fought to stay sober with them. Keep the blue mug. Cut 'never.' Say he became steady." Don't polish the draft prettier. The trap is one word.

WHAT THE NOTE CHANGES:
Without it, you bury him twice: once in the ground, once under a lie his widow must applaud. With it, the last line writes itself: "He was not always steady. He became steady — and Ruth was there for every year it took."
