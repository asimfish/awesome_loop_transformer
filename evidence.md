# Does Looping Beat a Standard Transformer?

[Back to the collection](README.md) · [Survey](survey/en/survey_en.md) · [Open models](models.md)

It depends on what you hold equal. A looped model has more computation per parameter, so comparing at equal size favors looping, and comparing at equal compute is the harder test.

- **Equal compute:** mixed. Recent mixture-of-experts recipes win, some with only two loops, and so do some redesigned dense models. Plain looping of dense language models tends to lose. A few comparisons match training time instead of FLOPs.
- **Equal parameters:** looping usually wins, but it spends more compute to do so.
- **Loops added to a trained model:** contested. Results depend on the method and on whether the extra inference compute is counted.

The tables are a selection of papers from this repository, last checked on December 23, 2026. Numbers come from the abstracts, or from the papers where an abstract leaves out a condition, and have not been reproduced here. Most papers propose a looped method, so expect some bias toward positive results.

## Equal training compute

| Paper | Scale | Held equal | Reported result | Outcome |
| --- | --- | --- | --- | --- |
| [SMELT](https://arxiv.org/abs/2609.01343) | MoE, up to 54B non-embedding | FLOPs per token, parameters, KV cache | Saves 6.8% to 18.0% of training FLOPs along the compute-optimal frontier | Looping wins |
| [Looped MoE scaling](https://arxiv.org/abs/2611.34276) | MoE, 69B and 51B | parameters and FLOPs | +1.16 and +2.29 points on average across four benchmarks after 1T tokens | Looping wins |
| [Loopie](https://arxiv.org/abs/2607.16051) | MoE, 20B with 2B active | training time; Loopie uses more FLOPs | Outperforms standard baselines, including a 30B model with 3B active | Looping wins |
| [LoopMoE](https://arxiv.org/abs/2606.04438) | MoE, 3B and 9B | parameters and FLOPs per token | Over 1 point better at 3B and about 3 points at 9B, averaged over nine benchmarks | Looping wins |
| [LOOM](https://arxiv.org/abs/2610.01153) | MoE, 700M | FLOPs, approximately | Best at 5 loops: perplexity falls from 18.36 to 16.54 and accuracy rises from 38.84% to 39.53% | Looping wins |
| [Recurloop](https://arxiv.org/abs/2612.03907) | 113M to 1.3B | tokens and FLOPs | Better at every scale, with up to 2.39x FLOP efficiency (2.0x without repeated data); also passes state between tokens | Looping wins |
| [Loopback](https://arxiv.org/abs/2611.07226) | 191M to 3B | tokens and executed depth | Lower loss with 40% to 75% of the baseline's Transformer parameters | Looping wins with fewer parameters |
| [LatentLoop](https://arxiv.org/abs/2610.19975) | MoE, 1.3B to 7B | training compute | Lower loss at every size; a fitted 19.0% compute saving over a standard MoE | Looping wins |
| [MoRE](https://arxiv.org/abs/2609.18176) | MoE, 114M to 1.15B | compute and parameters | Lower perplexity than standard MoEs; adjacent layers share only their experts | Looping wins |
| [RINS](https://arxiv.org/abs/2502.07503v4) | 300M–1B LMs and SigLIP-B/16 | parameters and training FLOPs (fewer tokens/examples for recursive models) | Lower LM loss; 600M Table 1 BoolQ 53.1% → 59.5%; Table 2 equal-compute SigLIP ImageNet 73.4% → 74.1% (+0.7 pp) with AAB | Looping wins after sufficient training compute |
| [Loop Scaling Laws](https://arxiv.org/abs/2609.40316) | MoE, trillion-token training | training compute | Matches a non-looped MoE about twice its size on reasoning benchmarks | Tie, at half the size |
| [Looped Models Done Right](https://arxiv.org/abs/2610.23036) | MoE, 8B (32B unrolled) | training and inference FLOPs | Better on DROP and GSM8K, equal on MATH500, and competitive elsewhere, with 75% fewer parameters | About even, at a quarter of the size |
| [Truncate or Not?](https://arxiv.org/abs/2610.26030) | nearly 600 runs | training compute, within 8% | Two loops reach lower loss than the compute-optimal standard model, with 27% fewer non-embedding parameters and 8% more compute | Looping wins, at 8% more compute |
| [Gated Recurrent Transformer](https://arxiv.org/abs/2608.15062) | GPT-2 Small to Large range | FLOPs | Matches the small baseline and approaches the larger ones; overtakes the medium one when both train on twice the tokens | Mixed |
| [Mixture-of-Recursions](https://arxiv.org/abs/2507.10524) | 135M to 1.7B | training FLOPs | Lower perplexity and better few-shot accuracy at smaller sizes; behind the dense baseline in a [later study's](https://arxiv.org/abs/2608.15062) rerun | Mixed |
| [MeSH](https://arxiv.org/abs/2510.07739) | 160M to 6.9B | compute | Recursive models often lag; the proposed fix beats the larger standard model at 1.4B by 1.06% | Mixed |
| [Loo-P](https://arxiv.org/abs/2611.36567) | language and vision | compute | Narrows but does not close the gap in language; in 3D reconstruction, better results with 34.6% fewer parameters | Standard wins in language, looping in vision |
| [CHASE](https://arxiv.org/abs/2607.10110) | looped Mamba, not a transformer | FLOPs | Competitive on downstream benchmarks with far fewer parameters, but deeper standard models have better perplexity | Standard wins on perplexity |
| [How Much Is One Recurrence Worth?](https://arxiv.org/abs/2604.21106) | about 50x range of training compute | training compute | Replacing unique layers with loops raises loss; a 410M model at 4 loops performs like a 580M model but costs as much to train as a 1B one | Standard wins |

**RINS comparison detail:** [Sections 3–6, Tables 1–3 and Figure 6 (v4)](https://arxiv.org/html/2502.07503v4) distinguish training compute from inference cost. AAB uses approximately 1.5× the baseline inference compute in the Table 2 SigLIP experiment. The larger ImageNet gain (77.3% → 79.6%, +2.3 pp) is from Table 3: both models see 40B examples, with the same parameter count, but the recursive model uses A³B with a 0.25 training skip probability. This is not an equal-training-FLOP result. The paper also investigates sharing the first A block's KV cache in subsequent recursions (Figure 6), reporting reduced gains but retained quality improvement. It does not provide measured inference latency or peak device-memory benchmarks.

## Equal parameters

Looping reuses layers, so at equal size the looped model generally does more computation.

| Paper | Scale | Held equal | Reported result | Outcome |
| --- | --- | --- | --- | --- |
| [Closing the Loop](https://arxiv.org/abs/2610.00673) | 1.4B | parameters, data, tokens | Better on all 12 benchmarks, including +14 points on GSM8K; at equal inference compute, a larger dense model is ahead or level on every one | Looping wins at equal size only |
| [Graph-Looped Transformer](https://arxiv.org/abs/2612.23876) | up to 1.11B baseline | parameter cap, tokens | Loss lower by about 0.14 to 0.16 nats at every size | Looping wins |
| [Gated Recurrent Transformer](https://arxiv.org/abs/2608.15062) | GPT-2 Medium range | parameters, data | Validation loss 2.76 against 2.84, at 3.6x the FLOPs | Looping wins |
| [Loop-Count Schedules](https://arxiv.org/abs/2611.29704) | 46M to 110M | parameters | Best looped model reaches 2.909 nats against 2.951, about a third of what real depth provides | Looping wins, modestly |
| [CART](https://arxiv.org/abs/2606.01495) | width 1024, about 1B tokens | stored parameters | Loses to the dense baseline by 1% to 2% | Standard wins |

## Loops added to a trained model

| Paper | Model | Held equal | Reported result | Outcome |
| --- | --- | --- | --- | --- |
| [MiMiMo](https://arxiv.org/abs/2612.13385) | 700B MoE | fine-tuning data | Pass rates 8.5 to 20.9 points above the unlooped model with 11% to 36% fewer generated tokens; matches an unshared second pass with 38% more parameters | Looping wins, with more compute per token |
| [There Is No Free Loop](https://arxiv.org/abs/2610.42030) | Qwen3 and Qwen3.5, 0.8B to 9B | parameters, then inference FLOPs | Only the 0.8B model beats both baselines; no gain at 4B or 9B over the same model without the loop | Looping wins only at 0.8B |
| [LoopRes](https://arxiv.org/abs/2611.31094) | six models up to 30B | not compute: looping uses 2x | Average score 29.1% higher (relative) than ordinary fine-tuning on Qwen3-1.7B | Looping wins, at 2x compute |
| [Post-Training Loops](https://arxiv.org/abs/2612.35102) | 9B and 27B hybrids | 1,024 thinking tokens | +4.8 and +4.7 points on math and science | Looping wins, with more compute per token |
| [Looped Qwen](https://arxiv.org/abs/2610.00673) | Qwen3-1.7B | continued training data and steps | Better on 8 of 8 and 9 of 11 benchmarks in two runs; Qwen3-4B stays ahead at similar inference compute | Looping wins only when compute is not counted |
| [TaH2](https://arxiv.org/abs/2609.35748) | post-trained looped models | test-time compute | Existing looped models underperform; choosing loops per token beats the baseline's peak by about 3.4 points on AIME | Standard wins by default, looping with adaptive depth |

## Reading the results

- **Check what is matched.** Equal FLOPs, equal training time, and equal inference latency are different tests. Few papers report all three.
- **Check the scale.** Gains can shrink or grow with size: There Is No Free Loop finds a gain only at 0.8B, while LoopMoE's advantage grows from 3B to 9B. The scaling studies above are the best guide.
- **Check the loop count.** SMELT and the best setting in Truncate or Not? use two loops, while LOOM does best with five.
- **Check the domain.** Vision and other refinement tasks seem to reuse layers more effectively than language does.

Know a comparison that is missing or misread? [Open an issue](https://github.com/asimfish/awesome_loop_transformer/issues/new/choose) with a link to the paper.
