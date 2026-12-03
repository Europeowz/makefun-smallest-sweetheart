# Smallest Sweetheart — build notes

Approach: reply `oh {name}, {mood-word} {recalled names}`. One shortest
word per mood (yay/hug/nap/safe/vent/hype/alone/game); all other reply
words lowercase, so no mood-word or banned-phrase leaks. Names recalled
only from user lines sharing a >=3-char word with the message; message
names go to `remember` (chunked to <=100 chars, <=10 entries). A
self-check appends " again" if the reply would repeat the last
companion line word for word (rule 8).

Validation (kit checker, `examples/reference/checker/pack/main.ts`):
10/10 public examples pass (ex1, ex2, p01–p08); 18/18 synthetic
adversarial cases pass (planted replies incl. exact-repeat, 55-line
history, recall by number/name/3-letter word, accented/hyphenated/
apostrophe names, 2-letter message, other-mood words in message).
Deterministic across runs; ~0.03s per case (cap 1.2s).
