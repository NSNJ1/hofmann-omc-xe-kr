# State-aware DFT+U calculations for Xe/Kr separation in Hofmann frameworks

This repository contains the numerical source data, computational analysis
utilities, and selected VASP input/output files associated with a study of
self-consistent Co 3d occupation-matrix states in
Co(pyz)[M(CN)4] (M = Ni, Pd, Pt) and a second Co-O framework.

## Branch-resolved Xe/Kr selectivity

The production defaults for Kr and Xe in Pd and Pt select different Co 3d
branches. For comparable adsorption energies, we tracked the same branch
across both gases using the full spin-up and spin-down matrices.

Start with [the consistent data](data/branch_response/README.md) and run
`python scripts/verify_branches.py`. All branches tested favor Xe. The Xe
preference order changes from Pd > Ni > Pt at Reference to Ni > Pd > Pt
for each of the two target branches.

The data and verification code for [v1.3.0](https://github.com/NSNJ1/hofmann-omc-xe-kr/releases/tag/v1.3.0)
are archived on [Zenodo](https://zenodo.org/records/25654165).
To cite this version, use [10.5281/zenodo.25654165](https://doi.org/10.5281/zenodo.25654165).
The [concept DOI](https://doi.org/10.5281/zenodo.24377760) identifies the archive series.

## What is included

- Processed numerical tables used in the manuscript analyses.
- Independent checks of the load-bearing numbers reported in the paper.
- Occupation-matrix parsing and comparison tools.
- Representative VASP text inputs and outputs for the second-framework
  calculations.
- Representative Hofmann `INCAR`, `KPOINTS`, `POSCAR`, and `CONTCAR` files.
- Reports describing successful and failed/stalled solver paths.
- Reduced charge-density slices and their summary table.

The manuscript figures were prepared separately by the author. This repository
does not contain plotting code or script-generated publication figures.

## What is intentionally not included

- `POTCAR` files, VASP binaries, and the OMC-enabled VASP binary. VASP and its
  PAW datasets must be obtained under the user's own license.
- `WAVECAR` files and the full 3D `CHGCAR` volume files. The reduced 120 x 120
  charge-density slices and their integral table are provided instead.
- Third-party papers, templates, or licensed software.

## Quick start

Python 3.11 or newer is recommended.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

python scripts/verify_key_numbers.py --output verification_key_numbers.json
python -m pytest
python scripts/check_release.py
```

On Windows PowerShell, activate the environment with
`.venv\Scripts\Activate.ps1`.

## Verify the numerical claims

```bash
python scripts/verify_key_numbers.py --output verification_key_numbers.json
```

The current result is in `branch_response_v1_3`. The separate historical
section preserves the earlier mixed-endpoint audit, the complex/bare
energy cancellation, the 650 eV energy checks, and the selected
Co3-squarate state separations from the released tables.

## Repository layout

| Path | Contents |
|---|---|
| `data/branch_response/` | Current tables, placement of cyanide and pyrazine atoms, paired matrices, energy profiles and pawEDA |
| `data/source_tables/hofmann_closeout/` | Historical Hofmann energy, state, convergence, and selectivity tables |
| `data/source_tables/hofmann_figure_20261025/` | Machine-readable source table for the target-family figure |
| `data/source_tables/v20_workdata/` | Figure-ready chemical-control, resolution, and cell-response tables |
| `data/source_tables/v20_origin/` | Long-form numeric exports retained for traceability |
| `data/source_tables/co3/` | Co3-squarate matrices, state distances, DOS, and gate reports |
| `data/raw_text_outputs/co3/` | Selected VASP text outputs for the Co3-squarate calculations |
| `data/inputs/hofmann_archive/` | Archived Hofmann VASP input and relaxed-structure text files |
| `data/charge_density/` | Reduced differential-density slices and integral summary |
| `scripts/` | Parsers, numerical verification, and release checks |
| `docs/` | Data dictionary, numerical scope, provenance, and VASP notes |
| `tests/` | Regression tests for the released numbers and parsers |

## Scientific scope

The adsorption ranking result is limited to the tested Hofmann family. Target names identify
the source of each occupation matrix. The matrices can vary across metals. The second Co-O framework
tests state existence and protocol sensitivity; its single-site adsorption
pilot does not establish a second material ranking.

See [docs/METHOD_SCOPE.md](docs/METHOD_SCOPE.md) for the exact claim
boundaries and [docs/DATA_DICTIONARY.md](docs/DATA_DICTIONARY.md) for field
definitions.

## Software and calculation settings

The released data were generated with VASP 6.4.3 using PBE, PAW potentials,
the Dudarev DFT+U formulation, and zero-damping DFT-D3. The Hofmann
calculations used a 600 eV cutoff and a Gamma-centered 4 x 4 x 4 mesh. The
Co3-squarate checks used Co `Ueff = 6.4 eV`, 3 x 3 x 3 and 4 x 4 x 4 meshes,
and 600/650 eV cutoffs. Full settings are listed in
[docs/VASP_AND_REPRODUCIBILITY.md](docs/VASP_AND_REPRODUCIBILITY.md).

## Licenses and citation

Original code in this repository is released under the MIT License. Original
data tables, structures, and reduced density data are released under CC BY
4.0, subject to the upstream rights of the published parent structures. See
[LICENSE](LICENSE) and [DATA_LICENSE.md](DATA_LICENSE.md).

Citation metadata is provided in `CITATION.cff`.

## Contact

Open an issue in this repository for questions about the data layout or
reproduction scripts. Questions requiring VASP/OMC implementation details
should identify the relevant calculation folder in
`data/raw_text_outputs/co3/`.
