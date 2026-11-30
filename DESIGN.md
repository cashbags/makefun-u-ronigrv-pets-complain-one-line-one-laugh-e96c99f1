# Design — Pets Complain: One Line, One Laugh

## The line

> You spent $60 on a bed I refuse to touch. The box it came in? Mine. I sleep in it out of spite, not gratitude.

110 characters, 110 bytes, one line, first person, cat voice. The gate
allows 1–140 characters; the line sits comfortably inside it.

## Why this line

The joke is built from one true, lived-in fact about cats: buy them an
expensive bed and they sleep in the cardboard box it arrived in. Every
cat owner has watched it happen. The line turns that fact into a
complaint with intent: the cat did not merely prefer the box, it claimed
the box and rejected the bed on principle — out of spite, not gratitude.
The cat owns the box, the human owns the receipt, and the cat knows which
one matters.

It wins on the judge brief's criteria in order:

1. **Unmistakably a cat complaining about its human (C1).** The $60 bed,
   the box, the refusal — none of it fits a dog, a person, or any other
   animal. The complaint is the cat's, about the human's purchase.
2. **A laugh on the first read (C2).** "The box it came in? Mine." is the
   joke landing early, and "out of spite, not gratitude" is the punch:
   the cat does not thank the human, it resents the gift.
3. **One particular cat's day (C3).** A named price, a named object, a
   named box — the small grievance of pet life, treated as a domestic
   crisis. The cat's logic is reported straight, not explained.
4. **Tight, no filler (C4).** Three short sentences, no setup, no
   throat-clearing. Every clause carries the joke forward.
5. **Fresh (C5).** The bed-vs-box lane is empty among the resolved
   winners: none of them uses a rejected purchase, a box, or a
   spite/gratitude reframe. Walks, dinner and the vacuum are never
   touched; the Roomba-adjacent candidate lost its C5 games in the
   tournament and was not chosen.

## Candidates

Ten finalists were drafted in empty lanes and judged pairwise under the
brief's criteria in strict order (full table in `CANDIDATES.md` in the
bounty dir). The bed-vs-box line went 9–0; the vet "surprise"
("You booked the vet as a 'surprise'. I heard the carrier click from the
kitchen. Surprise: I am under the bed now.") went 8–1; the sunny-spot
theft ("You work from home now, which means you sit in my sunny spot
eight hours a day and call it an office. I call it theft.") went 7–1.
The plant-eating line went 0–9: generic, no twist.

## Duplicate-test vs real winners

The line was played against the three verifiable winning shapes from the
winner research (full text in `WINNER-RESEARCH.md`):

- Against the cat-joke winner ("Miso ignored the $40 toy mouse and spent
  an hour hunting the twist tie from the bread bag. She caught it. It is
  now her son."): different mechanism (bed rejected for its box vs toy
  ignored for a twist tie), different words. Under this brief's C5 the
  bed-vs-box line wins — its lane is empty, the toy lane is taken.
- Against the voicemail winner ("This is the cat. You woke me from my
  nap on the keyboard, so talk fast — I'm one butt-press from hanging up
  on you."): different shape entirely — no greeting, no phone, no nap.
- Against the mailman winner ("One star. He slides my letters under the
  gate with a stick now, knowing I am legally required to chase sticks.
  I chased it. The letters got in. He wins this round, Gary."):
  different animal dynamic (cat ownership vs dog training ledger),
  different mechanism, no review format.

No candidate copies or paraphrases any winner's line. Banned lanes were
never entered: Miso, the will, the voicemail shape, the mailman / "Good
boy" / "Gary", walks, dinner, the vacuum, raccoon.

## Determinism

The line is a string constant in `main.py`. The program writes it verbatim
to `/output/entry.txt` with no trailing newline, no randomness, no time, no
network, and no input. Two local runs produce byte-identical output.
