# Does Looping Beat a Standard Transformer?

[Back to the collection](README.md) · [Survey](survey/en/survey_en.md) · [Open models](models.md)

It depends on what you hold equal. A looped model has more computation per parameter, so comparing at equal size favors looping, and comparing at equal compute is the harder test.

- **Equal compute:** mixed. Most recent mixture-of-experts recipes win, often with two loops, and so do a few redesigned dense models. One [controlled study](https://arxiv.org/abs/2611.34821) finds that the network's shape explains such a win, not the reuse of weights. Plain looping of dense language models tends to lose, and both dense scaling-law studies here favor no looping.
- **Equal parameters:** looping usually wins, but it spends more compute to do so.
- **Loops added to a trained model:** contested. Results depend on the method and on whether the extra inference compute is counted.

The tables are a selection of papers from this repository, last checked on December 24, 2026. Each row was checked against the full paper, because abstracts often leave out what was matched. The results have not been reproduced here. Most papers propose a looped method, so expect some bias toward positive results.

## Equal training compute

| Paper | Scale | Held equal | Reported result | Outcome |
| --- | --- | --- | --- | --- |
| [SMELT](https://arxiv.org/abs/2609.01343) | MoE, up to 54B non-embedding | FLOPs per token, parameters, KV cache | Saves 6.8% to 18.0% of training FLOPs along the compute-optimal frontier | Looping wins |
| [Looped MoE scaling](https://arxiv.org/abs/2611.34276) | MoE, 69B and 51B | parameters and FLOPs | +1.16 and +2.29 points on average across four benchmarks after 1T tokens | Looping wins |
| [Loopie](https://arxiv.org/abs/2607.16051) | MoE, 20B with 2B active | training time; Loopie uses more FLOPs | Outperforms standard baselines, including a 30B model with 3B active | Looping wins |
| [LoopMoE](https://arxiv.org/abs/2606.04438) | MoE, 3B and 9B | parameters and FLOPs per token | Over 1 point better at 3B and about 3 points at 9B, averaged over nine benchmarks | Looping wins |
| [LOOM](https://arxiv.org/abs/2610.01153) | MoE, 700M | FLOPs, approximately | Best at 5 loops: perplexity falls from 18.36 to 16.54 and accuracy rises from 38.84% to 39.53% | Looping wins |
| [Loopback](https://arxiv.org/abs/2611.07226) | 191M to 3B | tokens and executed depth | Lower loss with 40% to 75% of the baseline's Transformer parameters | Looping wins with fewer parameters |
| [LatentLoop](https://arxiv.org/abs/2610.19975) | MoE, 1.3B to 7B | parameters, KV cache, training FLOPs | Lower loss at every size; a fitted 19.0% compute saving over a standard MoE | Looping wins |
| [MoRE](https://arxiv.org/abs/2609.18176) | MoE, 114M to 1.15B | compute and parameters | Lower perplexity than standard MoEs; adjacent layers share only their experts | Looping wins |
| [RINS](https://arxiv.org/abs/2502.07503) | 300M to 1B, and SigLIP-B/16 | parameters, training FLOPs | Ahead on all six commonsense benchmarks at 600M; ImageNet 74.1% against 73.4% for SigLIP | Looping wins, at higher inference cost |
| [Loop Scaling Laws](https://arxiv.org/abs/2609.40316) | MoE, 1.3B against 2.9B | training compute | Ties on BBH and GSM8K, but trails over 14 benchmarks (46.9% against 50.2%) with 1.8x the inference compute | Standard wins overall |
| [Looped Models Done Right](https://arxiv.org/abs/2610.23036) | MoE, 8B (32B unrolled) | training and inference FLOPs | Better on DROP and GSM8K, equal on MATH500, and competitive elsewhere, with 75% fewer parameters | About even, at a quarter of the size |
| [LoopTitan](https://arxiv.org/abs/2611.34821) | MoE, 1.3B and 3B | parameters, FLOPs, KV cache | The looped recipe beats the standard model, but an unlooped model of the same deeper, narrower shape keeps all of the gain | Tie: the shape wins, not the looping |
| [Truncate or Not?](https://arxiv.org/abs/2610.26030) | nearly 600 runs | training compute | Two loops trail the standard model by 0.001 to 0.008 nats with 27% to 32% fewer non-embedding parameters; ahead only with 8% more compute | Standard wins narrowly |
| [Gated Recurrent Transformer](https://arxiv.org/abs/2608.15062) | GPT-2 Small to Large range | FLOPs | Matches the small baseline and approaches the larger ones; overtakes the medium one when both train on twice the tokens | Mixed |
| [Mixture-of-Recursions](https://arxiv.org/abs/2507.10524) | 135M to 1.7B | training FLOPs | Two loops win at 360M; three lose at 135M; both trail at 1.7B on the largest budget. Behind in a [later study's](https://arxiv.org/abs/2608.15062) rerun | Mixed |
| [MeSH](https://arxiv.org/abs/2510.07739) | 160M to 1.4B | compute | Plain loops lag. With the proposed fix, ahead at 1B and 1.4B and behind at 160M; a standard model with the same fix beats both | Mixed |
| [Loo-P](https://arxiv.org/abs/2611.36567) | language and vision | compute | Trails in language; in vision, better 3D reconstruction, mixed text-to-image, and worse class-to-image quality, with 35% to 45% fewer parameters | Standard wins in language, mixed in vision |
| [CHASE](https://arxiv.org/abs/2607.10110) | looped Mamba and Transformer, 50M to 370M | FLOPs | Competitive on downstream benchmarks with far fewer parameters, but deeper standard models have better perplexity | Standard wins on perplexity |
| [How Much Is One Recurrence Worth?](https://arxiv.org/abs/2604.21106) | about 50x range of training compute | training compute | Replacing unique layers with loops raises loss; a 410M model at 4 loops performs like a 580M model but costs as much to train as a 1B one | Standard wins |

## Equal parameters

Looping reuses layers, so at equal size the looped model generally does more computation.

| Paper | Scale | Held equal | Reported result | Outcome |
| --- | --- | --- | --- | --- |
| [Closing the Loop](https://arxiv.org/abs/2610.00673) | 1.4B | parameters, data, tokens | Better on all 12 benchmarks, including +14 points on GSM8K; at equal inference compute, a larger dense model is ahead or level on every one | Looping wins at equal size only |
| [Recurloop](https://arxiv.org/abs/2612.03907) | 113M to 1.3B | parameters, plus tokens or FLOPs | Better than same-size models. Without repeated data, 113M falls between 185M and 210M standard models at equal compute. Also passes state between tokens | Looping wins at equal size |
| [Graph-Looped Transformer](https://arxiv.org/abs/2612.23876) | up to 1.11B baseline | parameter cap, 30M unique tokens | Loss lower by 0.14 to 0.16 nats when training repeats the same tokens for 4 to 16 epochs | Looping wins when data is scarce and compute is free |
| [Gated Recurrent Transformer](https://arxiv.org/abs/2608.15062) | GPT-2 Medium range | parameters, data | Validation loss 2.76 against 2.84, at 3.6x the FLOPs | Looping wins |
| [Loop-Count Schedules](https://arxiv.org/abs/2611.29704) | 46M and 68M | parameters | Best looped model reaches 2.909 nats against 2.951; at equal compute, the standard model is ahead by about 0.10 nats | Looping wins at equal size only |
| [CART](https://arxiv.org/abs/2606.01495) | width 1024, about 1B tokens | stored parameters | Loses to the dense baseline by 1% to 2% | Standard wins |

## Loops added to a trained model

| Paper | Model | Held equal | Reported result | Outcome |
| --- | --- | --- | --- | --- |
| [MiMiMo](https://arxiv.org/abs/2612.13385) | 700B MoE | fine-tuning data | Pass rates 8.5 to 20.9 points above the unlooped model with 11% to 36% fewer generated tokens; matches an unshared second pass with 38% more parameters | Looping wins, with more compute per token |
| [There Is No Free Loop](https://arxiv.org/abs/2610.42030) | Qwen3 and Qwen3.5, 0.8B to 9B | parameters, then inference FLOPs | Only the 0.8B model beats both baselines; no gain at 4B or 9B over the same model without the loop | Looping wins only at 0.8B |
| [LoopRes](https://arxiv.org/abs/2611.31094) | six models up to 30B | training compute, in the second figure | Average score on Qwen3-1.7B 29.1% higher (relative) than fine-tuning, or 12.7% when fine-tuning gets equal training compute | Looping wins, at 2x inference compute |
| [Post-Training Loops](https://arxiv.org/abs/2612.35102) | 9B and 27B hybrids | 1,024 thinking tokens | +4.8 and +4.7 points on math and science | Looping wins, with more compute per token |
| [Looped Qwen](https://arxiv.org/abs/2610.00673) | Qwen3-1.7B | continued training data and steps | Better on 8 of 8 and 9 of 11 benchmarks in two runs; Qwen3-4B stays ahead at similar inference compute | Looping wins only when compute is not counted |
| [TaH2](https://arxiv.org/abs/2609.35748) | post-trained looped models | test-time compute | Existing looped models underperform; choosing loops per token beats the baseline's peak by about 3.4 points on AIME | Standard wins by default, looping with adaptive depth |

## Reading the results

- **Check what is matched.** Equal FLOPs, equal training time, and equal inference latency are different tests. Few papers report all three.
- **Check the scale.** Gains can shrink or grow with size: There Is No Free Loop finds a gain only at 0.8B, while LoopMoE's advantage grows from 3B to 9B. The scaling studies above are the best guide.
- **Check the loop count.** SMELT wins with two loops, and LOOM does best with four or five. In Truncate or Not?, two is the best looped setting, but no looping is slightly better at equal compute.
- **Check the domain.** Vision results depend on the task. At equal compute, Loo-P gains in 3D reconstruction but loses in class-to-image generation, and RINS gains in language but not in image classification.
- **Look for a control of the same shape.** Matching budgets forces a looped model to be deeper and narrower. Without an unlooped model of that shape, the gain cannot be credited to looping.
- **Check which experiment a number comes from.** RINS's largest ImageNet gain (77.3% to 79.6%) matches training examples, not compute. At equal compute, the gain is 0.7 points.
- **Expect slower inference.** At equal FLOPs, LoopMoE takes about 9% longer per token than its baseline. In TaH2, two loops take about 2.2 to 2.4 times as long, and adaptive looping about 1.3 times.

Know a comparison that is missing or misread? [Open an issue](https://github.com/asimfish/awesome_loop_transformer/issues/new/choose) with a link to the paper.
