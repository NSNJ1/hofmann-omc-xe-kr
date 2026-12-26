# Cross-gas branch comparison

Run `python scripts/verify_branches.py` from the project root. The data here
supersede the earlier Hofmann control interpretation under `source_tables`.
The fixed-cell, static DFT+U comparison uses one guest per cell. More
negative S = Eads(Xe) − Eads(Kr) means stronger Xe preference.

## Electronic branches and energy accounting

- Table1 reports S and the two target shifts in meV. Target labels identify
  the source of the occupation-matrix constraint. The final electronic
  solution was evaluated after release. The Pd/Pt default Xe solution
  belongs to Reference and the default Kr solution to Alternate state.
  Each was tracked across gases. For Ni the default is consistent.
- Table2 reports cutoff checks. In part b, value_1 and value_2 refer to the
  Kr-loaded and empty cells. Distances are joint spin-matrix norms.
- Co3d_matrices.csv contains 115 spin pairs. Each pair has five rows per spin
  in VASP output order. Rows and columns start at one. The SHA-256 value
  identifies the source OUTCAR. There are 22 gas/branch combinations at
  four stages (complex, frozen host, promolecule, union) and 27 host path
  interior points. The promolecule and union are intermediate states.
- pawEDA_endpoints.csv gives the underlying total energies and D3 terms.
  The dispersion, union and orbital terms sum to the fixed-geometry
  interaction. TableS2 reports Xe minus Kr for each term and the bare-host
  endpoint difference H. S = S_pawEDA + H + 17.07121 meV. The offset is
  the cell-matched gas difference (27.03014) minus the 12 Å gas difference
  (9.95893). It cancels for branch shifts in TableS1 and 6c.
- The 94.3–97.0% interval is H(target) − H(Reference) divided by
  S(target) − S(Reference) for the four Pd/Pt comparisons. For Ni,
  the host and interaction terms have opposite signs.

## Structure and paths

host_coordinates.csv lists fractional coordinates in an orthogonal cell
of dimensions 7.4027 × 7.4027 × 7.1261 Å. Zero-based atom indices are
M 0, Co 1, cyanide C 2–5, pyrazine C 6–9, equatorial cyanide N 10–13,
axial pyrazine N 14–15 and pyrazine H 16–19. The adjacent pairs in
bridge_distances.csv follow Co–N≡C–M (Å). TableS3 gives maximum atomic
displacements for the moving groups. The reported Cartesian RMS uses
60 components, including the two stationary metals.

The two 6b files contain nine five-point paths and two endpoint pairs.
For TableS4, least squares fits Aλ + Bλ(1−λ) to the five energies relative
to λ = 0 with equal weights. A estimates the calculated endpoint change.
B describes bowing relative to the fitted chord. No fit or interpolation
is supplied for the Pd/Pt Reference pairs. Alternate state remains distinct.

## Ligand comparison

Table3 contains the H, Me-pyz and F4-pyz controls. Use the initial columns
for the primary results. The final columns and TableS5 preserve a historical
protocol audit only. The same-ISMEAR=0 label does not imply that all
structures were recomputed on a single branch with identical settings.
In particular, the old Pd/Pt H baselines mix the default electronic endpoints.
Pd_Me_pyz.csv separates contact and relaxation along two construction routes.
The Kerker route reaches Alternate state. Both routes sum to +29.18050 meV.
