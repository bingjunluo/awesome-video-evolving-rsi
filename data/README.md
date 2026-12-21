# Video-RSI paper catalog

[Collection](../README.md) · [Method index](../papers.md) · [JSON data](papers.json)

Each record represents one paper. The order in [papers.json](papers.json) determines the order of both reading lists. The count includes each paper once, even if a method changes several components.

<!-- catalog:targets -->
## Browse by update target

Select a paper to open its method section. Counts use the primary target only. Related papers have a different primary target.

### Agent harness · 16

[Video-RSI](https://arxiv.org/html/2609.37950v1#S3.SS4) · [MetaVideoAgent](https://arxiv.org/html/2608.04587v1#S4.SS5) · [VideoHarness-RSI](https://arxiv.org/html/2608.24302v2#S3.SS2) · [Flex-RSI](https://arxiv.org/html/2611.08946v1#S3.SS2) · [VideoEvoHarness](https://arxiv.org/html/2610.15389v1#S3.SS3) · [VideoEvolve (Video Temporal Grounding)](https://arxiv.org/html/2610.01766v1#S3.SS4) · [VideoHarness-SRSI](https://arxiv.org/html/2610.19424v2#S4) · [OmniHarness-RSI](https://arxiv.org/html/2611.32951v1#S3.SS4) · [VidHarness](https://arxiv.org/html/2609.38413v1#S3.SS4) · [VideoHarness-SPACE](https://arxiv.org/html/2612.05546v1#S3.SS4) · [VideoCoEvo](https://arxiv.org/html/2612.01732v1#S3.SS4) · [MORSE](https://arxiv.org/html/2611.30011v1#S3.SS2) · [UW-Evolve](https://arxiv.org/html/2612.23990v1#S3.SS3) · [VideoFoundry](https://arxiv.org/html/2612.26190v1#S3.SS2) · [SubtleLens](https://arxiv.org/html/2612.29005v1#S4) · [VideoAHE](https://arxiv.org/html/2612.30523v1#S3.SS2)

**Related**  [VCC](https://arxiv.org/html/2612.06693v1#S4.SS3)

### Model weights · 9

[EvoGround](https://arxiv.org/html/2605.13803v3#S3.SS3) · [RECAST](https://arxiv.org/html/2611.40290v1#S5) · [StreamAPD](https://arxiv.org/html/2612.11333v2#S3.SS2) · [CAMEL](https://arxiv.org/html/2612.12962v1#S3.SS4) · [EvoVid](https://arxiv.org/html/2605.21931v1#S3) · [BiFocal](https://arxiv.org/html/2611.39242v1#S3.SS3) · [VideoEvolve (Memory and Retrieval)](https://arxiv.org/html/2610.10183v2#S3.SS4) · [PAST](https://arxiv.org/html/2612.16794v1#S4.SS2) · [JoyInside-Perception-VL](https://arxiv.org/html/2612.10616v1#S3.SS3)

### Reusable memory · 3

[OmniMemory](https://arxiv.org/html/2612.17453v1#S3.SS2) · [VCC](https://arxiv.org/html/2612.06693v1#S4.SS3) · [Beyond Detection](https://arxiv.org/html/2612.14314v2#S3.SS3)

**Related**  [UW-Evolve](https://arxiv.org/html/2612.23990v1#S3.SS3)

### Tools & skills · 4

[EvoMem](https://arxiv.org/html/2611.25889v1#Sx3.SSx3) · [VideoResearcher](https://arxiv.org/html/2609.19664v1#S3.SS3) · [EvoVAU](https://arxiv.org/html/2611.33808v1#S3.SS2) · [VideoGeneralist](https://arxiv.org/html/2612.23244v1#S3.SS4)

**Related**  [Flex-RSI](https://arxiv.org/html/2611.08946v1#S3.SS2) · [VCC](https://arxiv.org/html/2612.06693v1#S4.SS3) · [MORSE](https://arxiv.org/html/2611.30011v1#S3.SS2) · [UW-Evolve](https://arxiv.org/html/2612.23990v1#S3.SS3) · [SubtleLens](https://arxiv.org/html/2612.29005v1#S4) · [VideoAHE](https://arxiv.org/html/2612.30523v1#S3.SS2)
<!-- /catalog:targets -->

## How to read the charts

The first chart groups papers by the main component that changes after feedback. This is an editorial classification based on the linked method section. The data retain additional targets for selected hybrid methods.

| Primary target | How to assign it |
| --- | --- |
| Agent harness | The feedback changes the executable workflow, such as the order of evidence gathering, routing, or reasoning. |
| Model weights | Training changes model parameters, including policy weights, adapters, and encoders. A learned retrieval policy belongs here when its weights are the object of training. |
| Reusable memory | The method revises information that later queries or clips can reuse, such as facts, indexed representations, or prototypes. |
| Tools & skills | The method develops or revises reusable tools or skills that an agent can call again. |

For example, [VCC](https://arxiv.org/html/2612.06693v1#S4.SS3) changes a corpus representation, tools, and strategies. We count its reusable compiled corpus under memory. [MORSE](https://arxiv.org/html/2611.30011v1#S3.SS2) changes the program that manages streaming evidence and can add tools. We count it under the agent harness. [EvoMem](https://arxiv.org/html/2611.25889v1#Sx3.SSx3) revises retrieval skills, so it appears under tools and skills.

## Monthly counts

The line chart uses each listed paper’s first arXiv submission date in UTC. The table also shows when the repository added the paper. These counts describe this collection only. The last month can be incomplete.

<!-- catalog:months -->
| Month | First submitted to arXiv | Added to this list | List total |
| --- | ---: | ---: | ---: |
| 2026-05 | 2 | 0 | 0 |
| 2026-06 | 0 | 0 | 0 |
| 2026-07 | 0 | 0 | 0 |
| 2026-08 | 2 | 0 | 0 |
| 2026-09 | 4 | 0 | 0 |
| 2026-10 | 4 | 0 | 0 |
| 2026-11 | 7 | 0 | 0 |
| 2026-12 | 13 | 32 | 32 |

Collection snapshot through **2026-12-21**.
<!-- /catalog:months -->

## Maintaining the collection

1. Edit `data/papers.json`. Copy a record, replace its fields, and put it where it should appear. Keep the two VideoEvolve papers separate. A preprint and its published version share one record.
2. Check the video task, feedback, and update in the original method. Link the relevant section in `method_url`. Keep a primary source next to each official resource. For publication claims, use an official conference, journal, proceedings, or OpenReview record and distinguish workshops from the main program.
3. Use `submitted_on` for arXiv v1 from submission history and `added_on` for the first collection entry. Use ISO dates. Give new batches a short entry in `updates`. The placeholders `{added}` and `{total}` use counts through the indicated date. A missing batch entry receives a default summary. A correction can have its own dated message.
4. Run these commands from the repository root with Python 3.9 or later. Only the standard library is used.

```sh
python3 scripts/build.py
python3 scripts/build.py --check
```

Review the local changes before committing. The script only writes generated sections, badges, the method index and the four chart SVGs. Keep custom text outside the marked sections. To change the collection criteria or navigation, edit the unmarked part of the root README.

The check runs offline. It checks identifier, DOI and normalized title duplicates, source URL format, date ordering, generated content, local asset paths, three-line paper entries, and the three-column index. It cannot determine whether a website is live or whether a venue has accepted a paper. Verify those separately.

## Data fields

- `arxiv_id` identifies the unversioned paper. `arxiv_doi` identifies the preprint. Only use `publication_doi` for a separately verified publication DOI.
- `primary_target` takes one of `harness`, `weights`, `memory`, or `tools`. Optional secondary tags in `other_targets` do not add to the counts.
- `video_task` and `what_evolves` describe the task and the update. `method_url` links to the evidence for that description.
- Each item in `links` has a display label, a destination URL, and a source URL. A benchmark or project page can be listed independently of implementation code.
- `publication` stores the type, display label, and official source. A null field means the catalog has no verified record for that field.
