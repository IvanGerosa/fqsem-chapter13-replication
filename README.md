# FQSEM Chapter 13 synthetic replication

Companion materials for Ivan Gerosa, *FQSEM: Functional Monetary Coordination and Multidimensional Welfare*, White Paper v5.0 (14 November 2026), Table 3 and Figures 1 and 2. The experiment uses synthetic data.

## Reproduce the experiment

Extract the ZIP to a working copy and run `python replication/experiment.py` with
Python 3.12.14, NumPy 2.3.5 and Matplotlib 3.10.8. The PCG64 seed is
`20261112`. The experiment uses 10,000 paired draws and produces 60,000
run-level records across six combinations. The script regenerates the data
and the two PNGs. Keep a separate copy of the archived outputs. On Windows,
the original script can emit extra blank CSV lines.

## File-by-file licensing

Copyright (c) 2026 Ivan Gerosa.

**MIT.** Applies to the original replication code listed here. See [LICENSE-MIT.txt](LICENSE-MIT.txt).

- `replication/experiment.py`

**Creative Commons Attribution 4.0 International (CC BY 4.0).** Applies to these original documents and synthetic materials. Credit Ivan Gerosa and the title of this package, link to the [license](https://creativecommons.org/licenses/by/4.0/) and indicate any changes when reusing the material.

- `README.md`
- `replication/README.txt`
- `replication/config.json`
- `replication/results.json`
- `replication/synthetic_inputs.csv`
- `replication/synthetic_run_results.csv`
- `fig/cap13_fig1.png`
- `fig/cap13_fig2.png`

## Provenance and third-party components

The contents under `replication/` are unchanged from the verified
`FQSEM_Chapter13_Synthetic_Replication.zip`. The two PNGs are the original
files from `LOTTO_13/fig/` in `FQSEM_LOTTO_13_Capitolo_13_Editing.zip`.
They match the independently regenerated chart pixels. This package revises
the outer README, adds the licensing notice and includes the two verified
figures.

Python, NumPy and Matplotlib are external dependencies governed by their
own terms. The PNGs contain rasterized labels rendered with DejaVu Sans.
No third-party library or font files are bundled. The historical
`italy_source_values.csv` mentioned in the original README is excluded
and the script does not read it. The White Paper PDF is a separate work.

The original replication README records OpenAI ChatGPT/Codex assistance
with design, code and execution.

## Cite the White Paper

Gerosa, I. (2026). *FQSEM: Functional Monetary Coordination and Multidimensional Welfare* (v5.0). Zenodo. https://doi.org/10.5281/zenodo.24712958

The reproduction check covers Table 3 and Figures 1 and 2 (pp. 10-11). Empirical validation of the FQSEM hypotheses remains open. See [CITATION.cff](CITATION.cff) for citation metadata.

This companion adds citation metadata and this README section. The remaining files match the published Zenodo archive byte for byte.
