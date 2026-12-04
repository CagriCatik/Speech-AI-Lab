# Intent and slot evaluation

Define a closed intent inventory with explicit UNKNOWN and clarification outcomes. Evaluate macro-F1 as well as overall accuracy when class counts differ. Slot exact match is strict; normalised slot match may be appropriate for equivalent representations such as dates or numbers.

Build a test set of paraphrases, negation, incomplete commands, conflicting slots, out-of-domain requests and ASR errors. Separate recognition failure from semantic failure by evaluating both reference transcripts and actual ASR output.

A confidence threshold is not a calibrated probability unless calibration is established. Use a held-out set to select acceptance thresholds and measure false acceptance versus clarification frequency. Keep action dispatch deterministic and separate from the classifier.
