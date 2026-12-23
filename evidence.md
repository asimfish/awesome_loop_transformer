# Does Looping Beat a Standard Transformer?

[Back to the collection](README.md) · [Survey](survey/en/survey_en.md) · [Open models](models.md)

It depends on what you hold equal. A looped model has more computation per parameter, so comparing at equal size favors looping, and comparing at equal compute is the harder test.

- **Equal compute:** mixed. Recent mixture-of-experts recipes win, some with only two loops, and so do some redesigned dense models. Plain looping of dense language models tends to lose.
- **Equal parameters:** looping usually wins, but it spends more compute to do so.
- **Loops added to a trained model:** contested. Results depend on the method and on whether the extra inference compute is counted.

The tables collect papers in this repository whose abstracts report such a comparison, last checked on December 23, 2026. Numbers come from the abstracts and have not been reproduced here. Most papers propose a looped method, so expect some bias toward positive results.

## Equal training compute

| Paper | Scale | Held equal | Reported result | Outcome |
| --- | --- | --- | --- | --- |
| [SMELT](https://arxiv.org/abs/2609.01343) | MoE, up to 54B non-embedding | FLOPs per token, parameters, KV cache | Saves 6.8% to 18.0% of training FLOPs along the compute-optimal frontier | Looping wins |
| [Looped MoE scaling](https://arxiv.org/abs/2611.34276) | MoE, 69B and 51B | parameters and FLOPs | +1.16 and +2.29 points on average across four benchmarks after 1T tokens | Looping wins |
| [Loopie](https://arxiv.org/abs/2607.16051) | MoE, 20B with 2B active | training compute | Outperforms standard baselines, including a 30B model with 3B active | Looping wins |
| [LoopMoE](https://arxiv.org/abs/2606.04438) | MoE, 3B and 9B | parameters and FLOPs per token | Over 1 point better at 3B and about 3 points at 9B, averaged over nine benchmarks | Looping wins |
| [LOOM](https://arxiv.org/abs/2610.01153) | MoE, 700M | FLOPs, approximately | Best at 5 loops: perplexity falls from 18.36 to 16.54 and accuracy rises from 38.84% to 39.53% | Looping wins |
| [Recurloop](https://arxiv.org/abs/2612.03907) | 113M to 1.3B | tokens and FLOPs | Better at every scale, with up to 2.39x FLOP efficiency; also passes state between tokens | Looping wins |
| [Loopback](https://arxiv.org/abs/2611.07226) | 191M to 3B | tokens and executed depth | Lower loss with 40% to 75% of the baseline's Transformer parameters | Looping wins with fewer parameters |
| [Loop Scaling Laws](https://arxiv.org/abs/2609.40316) | MoE, trillion-token training | training compute | Matches a non-looped MoE about twice its size on reasoning benchmarks | Tie, at half the size |
| [Truncate or Not?](https://arxiv.org/abs/2610.26030) | nearly 600 runs | training compute, within 8% | Two loops reach lower loss than the compute-optimal standard model, with 27% fewer non-embedding parameters and 8% more compute | Mixed |
| [Gated Recurrent Transformer](https://arxiv.org/abs/2608.15062) | GPT-2 Small to Large range | FLOPs | Matches the small baseline and approaches the larger ones at the standard token budget | Mixed |
| [MeSH](https://arxiv.org/abs/2510.07739) | 160M to 6.9B | compute | Recursive models often lag; the proposed fix beats the larger standard model at 1.4B by 1.06% | Mixed |
| [Loo-P](https://arxiv.org/abs/2611.36567) | language and vision | compute | Narrows but does not close the gap in language; in 3D reconstruction, better results with 34.6% fewer parameters | Standard wins in language, looping in vision |
| [How Much Is One Recurrence Worth?](https://arxiv.org/abs/2604.21106) | about 50x range of training compute | training compute | Replacing unique layers with loops raises loss; a 410M model at 4 loops performs like a 580M model but costs as much to train as a 1B one | Standard wins |

## Equal parameters

Looping reuses layers, so at equal size the looped model generally does more computation.

| Paper | Scale | Held equal | Reported result | Outcome |
| --- | --- | --- | --- | --- |
| [Closing the Loop](https://arxiv.org/abs/2610.00673) | 1.4B | parameters, data, tokens | Better on all 12 benchmarks, including +14 points on GSM8K | Looping wins |
| [Graph-Looped Transformer](https://arxiv.org/abs/2612.23876) | up to 1.11B baseline | parameter cap, tokens | Loss lower by about 0.14 to 0.16 nats at every size | Looping wins |
| [Loop-Count Schedules](https://arxiv.org/abs/2611.29704) | 46M to 110M | parameters | Best looped model reaches 2.909 nats against 2.951, about a third of what real depth provides | Looping wins, modestly |
| [CART](https://arxiv.org/abs/2606.01495) | width 1024, about 1B tokens | stored parameters | Loses to the dense baseline by 1% to 2% | Standard wins |

## Loops added to a trained model

| Paper | Model | Held equal | Reported result | Outcome |
| --- | --- | --- | --- | --- |
| [MiMiMo](https://arxiv.org/abs/2612.13385) | 700B MoE | fine-tuning data | A second pass adds 0.74% more parameters and matches an unshared second pass that adds 38%, on three agentic benchmarks | Looping wins on size |
| [There Is No Free Loop](https://arxiv.org/abs/2610.42030) | Qwen3 and Qwen3.5, 0.8B to 9B | parameters, then inference FLOPs | Only the 0.8B model beats both baselines | Standard wins from 4B up |
| [LoopRes](https://arxiv.org/abs/2611.31094) | six models up to 30B | not compute: looping uses 2x | Improves Qwen3-1.7B by 29.1% over ordinary fine-tuning | Looping wins, at 2x compute |
| [Post-Training Loops](https://arxiv.org/abs/2612.35102) | 9B and 27B hybrids | 1,024 thinking tokens | +4.8 and +4.7 points on math and science | Looping wins, with more compute per token |
| [Looped Qwen](https://arxiv.org/abs/2610.00673) | Qwen3-1.7B | continued training | Better than the dense model on every benchmark evaluated | Looping wins, with more compute per token |
| [TaH2](https://arxiv.org/abs/2609.35748) | post-trained looped models | test-time compute | Existing looped models underperform; choosing loops per token beats the baseline's peak by about 3.4 points on AIME | Standard wins by default, looping with adaptive depth |

## Reading the results

- **Check what is matched.** Equal FLOPs, equal training time, and equal inference latency are different tests. Few papers report all three.
- **Check the scale.** Wins at a few hundred million parameters do not always hold at larger sizes. The scaling studies above are the best guide.
- **Check the loop count.** SMELT and the best setting in Truncate or Not? use two loops, while LOOM does best with five.
- **Check the domain.** Vision and other refinement tasks seem to reuse layers more effectively than language does.

Know a comparison that is missing or misread? [Open an issue](https://github.com/asimfish/awesome_loop_transformer/issues/new/choose) with a link to the paper.
