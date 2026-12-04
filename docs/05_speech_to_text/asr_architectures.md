# CTC, transducers and encoder-decoder ASR

## CTC

Connectionist Temporal Classification sums probabilities over frame-level paths that collapse to the target sequence. A blank token permits variable alignment; repeated labels collapse before blanks are removed. For example, [a, a, blank, a] collapses to aa. The loss is the negative log probability of all valid paths, typically computed with dynamic programming. Greedy frame decoding is not equivalent to finding the most probable output sequence. Prefix beam search combines paths with the same output prefix.

## RNN-T

A transducer combines an acoustic encoder, a prediction network conditioned on emitted labels, and a joint network. A blank advances acoustic time while a label advances output position. This supports incremental decoding when the encoder itself is causal or bounded-lookahead. Streaming suitability also depends on endpointing and decoder implementation.

## Attention encoder-decoder

The encoder transforms acoustic features into representations; the autoregressive decoder predicts each token conditioned on prior tokens and encoder output. Teacher forcing during training differs from inference with generated history. Full-context attention can introduce latency; chunked or causal variants need explicit context policies.

| Family | Alignment | Typical decoding |
| --- | --- | --- |
| CTC | Monotonic latent frame paths | Greedy or prefix beam |
| RNN-T | Monotonic time/label lattice | Transducer beam |
| Encoder-decoder | Learned attention | Autoregressive greedy or beam |

Compare model families on equal data, language, latency and resource budgets. Architecture alone does not determine accuracy.

Primary papers: [CTC](https://doi.org/10.1145/1143844.1143891), [RNN-T](https://arxiv.org/abs/1211.3711), [Listen, Attend and Spell](https://arxiv.org/abs/1508.01211).

## Validation status

Technical study notes; examples are analytical or proposed experiments, not measured benchmark results. Linked primary references are provided for further verification.
