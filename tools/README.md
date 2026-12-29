# Tools

Python 3.10 or later. Only `check_matching.py` needs an extra package (`openpyxl`). None of them changes the data files or goes online. Run any of the first three without arguments to see how to use it. `match_cords.py` is for use from Python; its first lines show how. The two test files run on their own. Download the two collections yourself:
- Open Khipu Repository, commit `4039ca5`: https://github.com/khipulab/open-khipu-repository
- Khipu Field Guide 2024 release: https://doi.org/10.5281/zenodo.10472429

| Program | What it does | How it was checked |
|---|---|---|
| `check_faults.py` | Recounts the main figures in items 2 to 7 of the fault list | All six lines give the listed counts at that commit |
| `check_matching.py` | Compares cord lengths for the 616 pairs and looks for workbooks that fit another record much better | It can score 533, and finds no such workbook in the corrected list. With `--names` added after the three paths, it finds the four misnumbered files |
| `cord_values.py` | Reads cord values from the recorded knots, by strict rules, and says when a cord does not fit them | 16 made-up cords (`test_cord_values.py`). At that commit it reads 22,377 of 38,854 first-level cords, finds no knots recorded on 12,985 and declines 3,492 |
| `match_cords.py` | Pairs the cords of two recordings of one khipu and leaves out cords with more than one good partner | It gives the same answer as trying every pairing on 1,500 small made-up cases (`test_match_cords.py`). With a wrong rule put in on purpose, that check fails. Both use the same costs, so this checks the search, not the costs. **Its accuracy on real khipus is not known** |
