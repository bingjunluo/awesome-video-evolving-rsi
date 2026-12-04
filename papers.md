# Self-Improvement in Video Understanding

This index covers recursive self-improvement (RSI), self-evolution, and agent harness evolution in video understanding. It identifies the video task and the component each method updates. The paper links lead to arXiv. Additional links point to the relevant method section or the authors' implementation.

| Paper | Video task | What evolves |
| --- | --- | --- |
| [Video-RSI](https://arxiv.org/abs/2609.37950) · [Method](https://arxiv.org/html/2609.37950v1#S3.SS4) | Long-video question answering | Executable harness for gathering evidence and reasoning, with frozen model weights |
| [MetaVideoAgent](https://arxiv.org/abs/2608.04587) · [Method](https://arxiv.org/html/2608.04587v1#S4.SS5) | Long-form video question answering | Code of the agent module implicated in a failure and any required dependencies |
| [VideoHarness-RSI](https://arxiv.org/abs/2608.24302) · [Method](https://arxiv.org/html/2608.24302v2#S3.SS2) | Long-video question answering | Executable context-construction programs around a frozen vision-language model |
| [EvoGround](https://arxiv.org/abs/2605.13803) · [Method](https://arxiv.org/html/2605.13803v3#S3.SS3) | Video temporal grounding | Proposer and solver policies trained by alternating reinforcement learning on unannotated videos |
| [VideoEvoHarness](https://arxiv.org/abs/2610.15389) · [Official implementation](https://github.com/Wei-Xin-Xu/VideoEvoHarness#harness-evolution) | Video question answering | Questioner and Solver harnesses, with frozen model weights |
| [VideoEvolve (Video Temporal Grounding)](https://arxiv.org/abs/2610.01766) · [Method](https://arxiv.org/html/2610.01766v1#S3.SS4) | Video temporal grounding | Executable grounding workflows and instructions around a frozen video-language model |
| [EvoVid](https://arxiv.org/abs/2605.21931) · [Method](https://arxiv.org/html/2605.21931v1#S3) | Video question answering and temporal reasoning | Separate questioner and solver LoRA adapters initialized from the same base model and trained alternately with GRPO |
| [VideoHarness-SRSI](https://arxiv.org/abs/2610.19424) · [Method](https://arxiv.org/html/2610.19424v2#S4) | Video question answering, including streaming, and temporal grounding | Executable video harness components around a frozen vision-language model |
| [BiFocal](https://arxiv.org/abs/2611.39242) · [Method](https://arxiv.org/html/2611.39242v1#S3.SS3) | Long-video question answering and reasoning | Separate Reader and orchestrator LoRA adapters over a frozen base model, governing how memory is used within a video |
| [OmniHarness-RSI](https://arxiv.org/abs/2611.32951) · [Method](https://arxiv.org/html/2611.32951v1#S3.SS4) | Omnimodal question answering, including audio-visual video | Modality routing, evidence localization, and perception workflows around frozen models |
| [EvoMem](https://arxiv.org/abs/2611.25889) · [Method, p. 5](https://arxiv.org/pdf/2611.25889#page=5) | Long-video question answering | A reusable bank of retrieval skills for time-indexed video memory, with frozen model weights |
| [VideoEvolve (Memory and Retrieval)](https://arxiv.org/abs/2610.10183) · [Method](https://arxiv.org/html/2610.10183v1#S3.SS4) | Long-video question answering | Memory augmentation and retrieval policies, trained alternately while the other policy is fixed |
| [VidHarness](https://arxiv.org/abs/2609.38413) · _Abstract_ | Long-video question answering under frame budgets | Executable video harnesses around a frozen vision-language model |
| [VideoResearcher](https://arxiv.org/abs/2609.19664) · _Abstract_ | Long-video understanding | A reusable toolbox of executable video tools, with frozen model weights |

[Paper list and project links](README.md#papers) · [BibTeX](references.bib)
