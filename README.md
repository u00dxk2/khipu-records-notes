# Khipu records: faults, a corrected matching, and fifteen ideas that mostly stopped

Khipus are Andean records made of knotted cords. We used two public collections that overlap: the **Open Khipu Repository** (OKR) and the **Khipu Field Guide** (KFG). In December 2026 we spent about two weeks testing ideas on them. This folder holds the parts that may save someone else time.

**We did not learn what any Inka khipu says.** Nothing here gives a new meaning to a colour, a knot or a number. One tool reads numbers from knots by the usual decimal rules.

## What is here
| Folder | What it holds |
|---|---|
| [`faults/`](faults/faults.md) | Things in the public records that are easy to misread, with counts, and the earlier reports we found |
| [`matching/`](matching/README.md) | Which 2024 Field Guide workbook goes with which OKR record: 616 pairs |
| [`ideas/`](ideas/fifteen-ideas.md) | The 15 ideas we tried, how far each got, and why the work stopped there |
| [`tools/`](tools/README.md) | Four small programs, with their checks |

## How far to trust it
- AI systems did the work under David Kooi's direction. Anthropic's Claude did most of it, OpenAI's Codex checked many parts, and other models helped with some. **We asked no khipu scholar to review it, and we know of no such review.**
- We handled no khipu. Everything rests on records made by others.
- The main counts are for fixed versions: OKR at commit `4039ca5` (August 2026) and the KFG 2024 release (Zenodo 10472429). One comparison uses the live Field Guide as it stood on 19 December 2026. The live Field Guide has been revised a good deal since 2024. Use it for new work.

## Whose data this is, and what the terms allow
| File | Comes from | Terms of the source | What we did |
|---|---|---|---|
| `matching/okr-to-kfg-2024.csv` | Maria Contreras, Disentangle Lab, [khipu-okr-kfg-concordance](https://github.com/Disentangle-Lab/khipu-okr-kfg-concordance) at `bf63be7` | Apache-2.0: you may pass it on if the licence and the credits in the notice go with it, and changed files say so | **Changed file.** Kept 610 of 611 pairs and only the two name columns, changed 1 pair, added 5 and added four columns |
| The same file, `length_score` | Cord lengths in OKR and in the KFG 2024 release | OKR: MIT. KFG: an MIT licence inside the release, CC BY 4.0 on its Zenodo page. MIT asks that its copyright and permission notices travel with copies; CC BY asks for credit | Calculated from both; no lengths are copied |
| `faults/museum-numbers.csv` | OKR: `khipu.db` and `okr-kh-numbers.csv` | The repository's one licence file is MIT: reuse allowed if the copyright and permission notices travel with it. Its Zenodo page says only "other (open)" | Selected 56 records and set the two files side by side, with line breaks tidied. The registry's comments are left out |
| `faults/faults.md` | Our counts from OKR, the KFG 2024 release and the live KFG on 19 December 2026; a comparison with the Aschers' printed databooks; a simulation of a published KFG formula | Our text, CC BY 4.0. It gives our findings and counts; no page, picture or table is copied | Written here |
| `ideas/fifteen-ideas.md` | Our own notes | Our text, CC BY 4.0. It names the main sources of ideas and data, and the related work we found | Written here |
| `tools/*.py` | Our own code. It reads OKR and KFG files that you download yourself | MIT | Written here |
| The `README.md` files | Our own text | CC BY 4.0 | Written here |

**Licences.** Our code is under MIT and our text under CC BY 4.0, both by David Kooi, 2026. The two data tables keep the licences of their sources: `matching/okr-to-kfg-2024.csv` stays under Apache-2.0 and `faults/museum-numbers.csv` under the OKR's MIT licence. [`LICENSE.md`](LICENSE.md) says which licence covers which file, and [`licenses/`](licenses/) holds the source licences.

**Left out on purpose:** museum photographs, books, theses, papers and saved web pages. Most belong to others.

## Please cite the sources first
- **Open Khipu Repository**, https://doi.org/10.5281/zenodo.18025748. Its [contributors](https://github.com/khipulab/open-khipu-repository/blob/master/contributors) page names the people behind it.
- **Khipu Field Guide**, Ashok Khosla and contributors, https://www.khipufieldguide.com; 2024 release by Manuel Medrano and Ashok Khosla, https://doi.org/10.5281/zenodo.10472429.
- **Maria Contreras**, https://doi.org/10.5281/zenodo.24619586, for the matching this one is built on.
- **Marcia Ascher and Robert Ascher**, *Code of the Quipu: Databook* (1978) and *Databook II* (1988).

To cite this folder: David Kooi, *khipu-records-notes*, 2026, https://github.com/u00dxk2/khipu-records-notes. Please cite the sources above as well.
