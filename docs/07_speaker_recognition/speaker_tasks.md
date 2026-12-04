# Speaker identity and diarisation

Speaker verification is a binary same-speaker decision; identification selects a known identity; diarisation assigns time intervals to speaker clusters. A speaker embedding is a representation, not an identity guarantee.

For verification, vary the threshold and measure false acceptance and false rejection. Equal error rate is the operating point where those rates are equal or approximately equal. For diarisation, define collar and overlap handling before reporting diarisation error rate.

Separate speaker identities across training and evaluation when evaluating generalisation. Use consented data and document retention. Do not infer identity or sensitive traits from arbitrary public recordings. Synthetic speaker labels are sufficient for orchestration tests.
