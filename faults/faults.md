# Easy to misread in the public khipu records

Some of these may be conventions and not mistakes. Counts are for OKR `khipu.db` at commit `4039ca5` and the Khipu Field Guide's 2024 release, unless a line says otherwise. `tools/check_faults.py` recounts the main figures in items 2 to 7, and `tools/check_matching.py`, given its three paths and `--names`, shows item 8. See [`tools/`](../tools/README.md) for how to run them.

We looked for earlier reports in the OKR's public issues and in public code on GitHub. **That search was partial.** "None found" means only that. If you reported one of these first and are not named, please say so.

## In the Open Khipu Repository
| # | What to watch for | Count | What can go wrong | Earlier reports we found |
|---|---|---|---|---|
| 1 | **The museum number is listed under another khipu** in the repository's own registry | 56 of 619 records, comparing khipus whose museum and city are written the same way in the registry, and ignoring spaces and brackets in the numbers. In 34 the two numbers differ by more than the last letter, and for 33 of these the registry has the number under the very next khipu. In 22 only the last letter differs. Four more cross museum names and are not in our list: KH0223, KH0264, KH0348 and KH0588 | Joining on the museum number alone can attach the wrong record | Maria Contreras listed 146 differences between OKR and a newer Field Guide build (December 2026). We compared OKR with its own registry ([OKR issue 7](https://github.com/khipulab/open-khipu-repository/issues/7), 19 December). List: `museum-numbers.csv` |
| 2 | **`knot_cluster.TOTAL_VALUE` holds only zeros and blanks** | 47,814 zeros and 12,355 blanks in 60,169 rows | The zeros look like real ones | Agustín Da Fieno Delucchi's toolkit noted that 20% are missing (file dated March 2026). Contreras (27 November 2026) and wil-pe (28 November) reported the zeros too |
| 3 | **Knots without an order number** | 4,043 knot groups in 83 khipus have two or more, among knots linked to a cord | Keeping one such row per group loses 13,060 rows. Keeping them all matches the recorded number of knots in all 4,043 groups. The records cannot show whether any are duplicates | The same toolkit noted that 23% of knots lack the number. None found for the group counts |
| 4 | **Knots that name a cord that is not there** | 526 rows, 124 cord numbers | An inner join to the cord table drops them silently | Contreras (27 November 2026), wil-pe (28 November). Da Fieno Delucchi's toolkit had filtered out 526 knots "for data quality", without saying why |
| 5 | **Group number 0** | 916 first-level cords in 12 khipus | It has no entry in the group table. It may simply mean "not grouped" | None found |
| 6 | **Khipus with no attached cords in the database** | 7 of 619, all in Dallas | They count as khipus but bring no cord values | wil-pe (612 of 619 khipus have cords); Contreras's published matching also shows no OKR cords for these seven |
| 7 | **Attachment codes on the Aschers' khipus** | Of 6,909 first-level cords, 6,072 say U, "unknown". Another 630, on 17 khipus, say R or V | U can pass for an observation. The parts of the Aschers' books we read give no side, and we could not trace where the R and V codes came from | The Khipu Database Project's own pages say the Aschers did not originally record cord attachment. None found for the counts |

Item 7 counts khipus whose record carries an Ascher number both now and originally.

## In the Khipu Field Guide's 2024 release
| # | What to watch for | Count | What can go wrong | Earlier reports we found |
|---|---|---|---|---|
| 8 | **Four workbooks carry the wrong khipu number** | `KH0197`, `KH0227`, `KH0267` and `KH0350` hold the cords of KH0198, KH0228, KH0268 and KH0351 | Joining on the number compares two different khipus | Contreras found KH0227, KH0267 and KH0350 entered twice in the release's summary, and no longer doubled in a newer build. Cord lengths then showed us why, and showed KH0197 too ([issue 1](https://github.com/Disentangle-Lab/khipu-okr-kfg-concordance/issues/1)) |
| 9 | **A value of 0 can be a lost cord** | In 190 tables that we judged to be copies of the Aschers' printed pages, 549 matched cords printed as "?" alone have the value 0 | An unknown value passes for a real zero. The `Termination` column helps: B means broken. It does not mark them all | None found |
| 10 | **Knot positions agree with OKR almost everywhere** | 7,028 of 7,061 Ascher knot groups that we could match and that have a position in both | The two collections may share one source, so agreement does not confirm a measurement | None found |
| 11 | **The "Benford Match" cut-off in the published notebook** | With no zeros, digits spread exactly evenly from 1 to 9 score 0.820 and pass the 0.625 line | In simulations, how many cords count as zero strongly affected who passed. We did not read the live site's code | The formula is Ashok Khosla's. None found for this check |

**The live Field Guide has moved on.** On 19 December 2026 we compared 616 khipus we could identify with confidence, and 524 had changes in their cord tables. Of the 34 records in item 1, none had the database's number there:
- 16 had the registry's number, and 1 more listed it among several;
- 10 in Dallas shared one part of a two-part number with the registry, and 2 more had that part with a further label added;
- 5 had no workbook under that khipu number.

## Also reported by others
We did not find these first, and we have not checked them all.
- **Fourteen alternate recordings, and data for KH0701, that OKR lacks:** Edinson Sánchez, [OKR issue 1](https://github.com/khipulab/open-khipu-repository/issues/1), August 2026.
- **KH0469 and KH0470 may be one khipu:** suggested by Karen Thompson in December 2025. The registry lists them as VA63038(A) and VA63038(B), and says the objects share one accession number and Urton assigned the letters.
- **Fourteen extra rows in the main-cord table:** Contreras and wil-pe, November 2026.
- **Thirteen links between khipus that look like import errors:** Contreras, [data-quality note](https://github.com/Disentangle-Lab/khipu-structural-graphs/blob/main/docs/OKR_DATA_QUALITY_ISSUE.md), November 2026.
- **Colour records that name missing cords:** Contreras (about 330 different cords) and wil-pe (416 rows), November 2026; studied further in [storozhukkk/khipu-research](https://github.com/storozhukkk/khipu-research) (E03), December 2026.

## An open question
We could not find a written rule for which end of the cord the Urton and Harvard distances start from. The Aschers state theirs. The question is in [OKR issue 6](https://github.com/khipulab/open-khipu-repository/issues/6).
