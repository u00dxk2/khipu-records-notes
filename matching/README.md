# Which 2024 Field Guide workbook goes with which OKR record

`okr-to-kfg-2024.csv` pairs 616 of the 619 records in the Open Khipu Repository (commit `4039ca5`) with a workbook in the Khipu Field Guide's 2024 release (Zenodo 10472429).

**This is Maria Contreras's work with corrections.** Of the 611 pairs published in [khipu-okr-kfg-concordance](https://github.com/Disentangle-Lab/khipu-okr-kfg-concordance), 610 stand as they were.

| Column | Meaning |
|---|---|
| `okr_num` | KH number in the Open Khipu Repository |
| `kfg_2024_workbook` | File name in `KFG_DB_Excel`, without `.xlsx` |
| `source_of_pair` | `Contreras 2026`, `changed here` or `added here` |
| `basis` | `name`: taken from Contreras, who paired by KH number or by the investigator's number for the khipu, such as `QU01`. `cord lengths`: paired here because the lengths fit. `alias`: paired here because both names are listed for one khipu |
| `length_score` | How well the cord lengths agree, 0 to 1. Empty if either record has fewer than 10 usable lengths |
| `file_notice` | The same on every row: says this file was changed from Contreras's |

## What changed
| OKR record | Workbook | Score | Why |
|---|---|---|---|
| KH0197 | `UR1180` | 1.00 | Changed. Workbook `KH0197` holds the cords of KH0198 |
| KH0198 | `KH0197` | 1.00 | Added |
| KH0228 | `KH0227` | 1.00 | Added. The file carries the number before it |
| KH0268 | `KH0267` | 1.00 | Added. The same |
| KH0351 | `KH0350` | 1.00 | Added. The same |
| KH0099 | `MM1086` | 0.37 | Added. The OKR registry and the live Field Guide list both names for this khipu. The low score is weak support |

Scores are rounded to two decimals.

KH0146, KH0208 and KH0419 have no workbook that we could identify.

## How sure is it
- 533 pairs could be scored. 503 score exactly 1, another 19 score from 0.90 up to 1, 8 from 0.50 up to 0.90, and 3 below 0.50. Four of the 19 round up, so the file shows 1.00 for 507.
- The three lowest are KH0033 (0.19), KH0592 (0.32) and KH0099. The live Field Guide's log says KH0033 merges three recordings. We have not explained KH0592.
- Among the 616 workbooks listed, our check found none that fits another OKR record much better than its own (a score of at least 0.90, and at least 0.20 higher). Records with few lengths could still hide a mistake.
- **83 pairs could not be scored.** They rest on Contreras's pairing. We could not test them this way.
- A high score does not prove two independent recordings: the collections share sources.

**Do not carry this over to the live Field Guide by file name.** Some files there have been renumbered, merged or split.
