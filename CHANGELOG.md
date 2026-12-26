# Changelog

## 1.3.0 - 2026-12-26

- Track the same electronic branch for both guests and separate historical mixed controls.
- Identify the equatorial donors and neighboring carbon atoms as bridging cyanide.
- Add 115 pairs of spin matrices, 22 pawEDA cases, six host geometries, path fits and ligand controls.
- Reconstruct the main numerical results from the new data during testing.
- Archive the source ZIP and verification JSON on Zenodo under version DOI
  [10.5281/zenodo.25654165](https://doi.org/10.5281/zenodo.25654165).

## 1.2.0 - 2026-12-02

- Removed plotting scripts and script-generated figure artifacts.
- Removed plotting dependencies and the CI figure-regeneration step.
- Clarified that manuscript figures were prepared separately by the author.
- Retained numerical source tables, state-matrix parsers, computational
  checks, selected VASP text outputs, and reduced charge-density data.
- Added release checks that reject plotting scripts or generated figure trees.
- Published the archived release under Zenodo version DOI
  `10.5281/zenodo.24724809`.

## 1.1.0 - 2026-11-20

- Reduced the public repository from the full historical workspace to 145
  reviewable files.
- Retained all numerical tables needed by the released checks and figures.
- Retained six normalized Co3-squarate endpoints and representative Hofmann
  input decks.
- Kept the complete v1.0.0 workspace only in the local `E:\git` archive.
- Published the source/data archive in Zenodo under
  `10.5281/zenodo.24377761`.
- Deferred high-resolution TIFF figures because figure production is not yet
  final.

## 1.0.0 - 2026-11-20

- Initial public release of the processed numerical tables.
- Added independent checks for the load-bearing energy and selectivity values.
- Added complete occupation-matrix parsing and comparison tools.
- Added selected Co3-squarate VASP text outputs, including failed solver paths.
- Added archived Hofmann input structures and calculation settings.
- Added reduced differential-charge-density slices and source documentation.
- Added regression tests for the released numerical claims.
