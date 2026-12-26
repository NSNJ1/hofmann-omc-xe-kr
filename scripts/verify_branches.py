"""Reconstruct the branch comparison using the published endpoint data."""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[1] / "data" / "branch_response"


def rows(name):
    with (DATA / (name + ".csv")).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def check(test, reason):
    if not test:
        raise ValueError(reason)


def match(a, b, tol=1e-7):
    check(abs(float(a) - float(b)) < tol, f"{a} differs from {b}")


def verify():
    # Independent geometry reconstruction from the original fractional coordinates.
    lattice = np.array([7.4027, 7.4027, 7.1261])
    group_max = defaultdict(float)
    rms = {}
    for m in ("Pd", "Pt", "Ni"):
        atoms = [r for r in rows("host_coordinates") if r["metal"] == m]
        check([int(r["index0"]) for r in atoms] == list(range(20)), m)
        frac = np.array(
            [[[float(r[g + "_" + k]) for k in "xyz"] for r in atoms] for g in ["Kr", "Xe"]]
        )
        for coords in frac:
            for n in range(10, 14):
                chain = coords[[1, n, n - 8, 0]]
                diff = np.diff(chain, axis=0)
                co_n, n_c, c_m = np.linalg.norm((diff - np.rint(diff)) * lattice, axis=1)
                check(2 < co_n < 2.3 and 1.1 < n_c < 1.22 and 1.8 < c_m < 2.1, "bridge geometry")
                check(
                    atoms[n]["site"] == "Equatorial cyanide N"
                    and atoms[n - 8]["site"] == "Cyanide C",
                    "bridge assignment",
                )
            for n in (14, 15):
                diff = coords[6:10] - coords[n]
                check(
                    sum(np.linalg.norm((diff - np.rint(diff)) * lattice, axis=1) < 1.45) == 2,
                    "ring geometry",
                )
        step = frac[1] - frac[0]
        shift = (step - np.rint(step)) * lattice
        rms[m] = round(float(np.sqrt(np.mean(shift**2))), 9)
        for r, v in zip(atoms, np.linalg.norm(shift, axis=1), strict=True):
            match(r["displacement_A"], v)
            key = m, r["site"]
            group_max[key] = max(group_max[key], v)
        for r in rows("TableS3"):
            match(group_max[m, r["Site"]], r[m + "_max_displacement_A"])
    blocks = defaultdict(dict)
    energies = {}
    for r in rows("Co3d_matrices"):
        key = r["metal"], r["branch"], r["gas"], r["role"], r["interpolation_lambda"]
        energies[key] = float(r["TOTEN_eV"])
        blocks[key][r["spin"], int(r["row"])] = [float(r["col" + str(i)]) for i in range(1, 6)]
    check(len(blocks) == 115, "matrix count")
    for block in blocks.values():
        for spin in ["up", "down"]:
            arr = np.array([block[spin, j] for j in range(1, 6)])
            check(np.allclose(arr, arr.T, atol=0.0005), "matrix symmetry")
    ep = {}
    for r in rows("pawEDA_endpoints"):
        m, s, g = r["metal"], r["branch"], r["gas"]
        for role, field in [
            ("host", "host"),
            ("complex", "final"),
            ("promolecule", "promolecule"),
            ("union", "union"),
        ]:
            match(energies[m, s, g, role, ""], r["E_" + field + "_total_eV"])
        en = [float(r["E_" + x + "_total_eV"]) for x in ("final", "host", "gas", "union")]
        f, h, gas, u = en
        d = float(r["D3_final_eV"]) - float(r["D3_host_eV"]) - float(r["D3_gas_eV"])
        ep[m, s, g] = 1000 * np.array([f, h, gas, d, u - h - gas - d, f - u])
    check(len(ep) == 22, "missing endpoints")

    def matrix(key):
        return np.array([blocks[key][s, i] for s in ("up", "down") for i in range(1, 6)])

    drift = []
    separation = []
    for m, s, g in ep:
        final = matrix((m, s, g, "complex", ""))
        other = "Xe" if g == "Kr" else "Kr"
        drift.append(np.linalg.norm(final - matrix((m, s, other, "complex", ""))))
        for m2, s2, g2 in ep:
            if m2 == m and g2 == other and s2 != s:
                separation.append(np.linalg.norm(final - matrix((m, s2, other, "complex", ""))))
    check(max(drift) < min(separation), "cross-gas assignment")
    vals = {}
    for r in rows("TableS2"):
        m, s = r["Metal"], r["Branch"]
        f, h, g, d, u, o = ep[m, s, "Xe"] - ep[m, s, "Kr"]
        for v, k in zip(
            [d, u, o, d + u + o, h, f - 9.95893],
            [
                "S_pawEDA_dispersion_meV",
                "S_pawEDA_union_meV",
                "S_pawEDA_orbital_meV",
                "S_pawEDA_total_meV",
                "Host_fixed_meV",
                "S_production_meV",
            ],
            strict=True,
        ):
            match(v, r[k])
        match(g - 9.95893, 17.07121)
        vals[m, s] = np.array([d, u, o, h, f - 9.95893])
        check(f - 9.95893 < 0, "Xe preference")
    shifts = {}
    ratios = []
    for r in rows("TableS1"):
        m, s = r["Metal"], r["Target"]
        change = vals[m, s] - vals[m, "Reference"]
        for v, k in zip(
            change,
            [
                "Delta_D3_meV",
                "Delta_union_meV",
                "Delta_orb_meV",
                "Delta_host_preparation_meV",
                "Delta_S_total_meV",
            ],
            strict=True,
        ):
            match(v, r[k])
        match(sum(change[:4]), change[4])
        match(change[0], 0)
        shifts[m + " / " + s] = round(float(change[4]), 5)
        if m != "Ni":
            ratios.append(float(100 * change[3] / change[4]))
    for r in rows("Table1"):
        m = r["metal"]
        match(vals[m, "Reference"][-1], r["Reference_S_meV"])
        for t in ["Ni", "Pd"]:
            s = t + "–Kr target"
            match(vals[m, s][-1], r[t + "_Kr_target_S_meV"])
            match(
                vals[m, s][-1] - vals[m, "Reference"][-1],
                r[t + "_Kr_target_shift_from_Reference_meV"],
            )
    paths = defaultdict(list)
    for r in rows("6b_host_paths_canonical") + rows("6b_alternate_state_complete_paths_SI"):
        m, s = r["metal"], r["state_label"]
        x = float(r["interpolation_lambda"])
        if 0 < x < 1:
            match(r["E_total_eV"], energies[m, s, "", "host_path", str(x)])
        paths[m, s].append((x, float(r["deltaE_host_meV"])))
    fit_error = []
    for r in rows("TableS4"):
        m, s = r["Metal"], r["Path"]
        x, y = np.array(sorted(paths[m, s])).T
        match(y[-1], vals[m, s][3])
        if m != "Ni" and s == "Reference":
            check(list(x) == [0, 1] and not r["Curvature_B_meV"], "unsupported Reference fit")
        else:
            check(list(x) == [0, 0.25, 0.5, 0.75, 1], "missing interior")
            a, b = np.linalg.lstsq(np.column_stack([x, x * (1 - x)]), y, rcond=None)[0]
            match(a, r["Linear_slope_meV"])
            match(b, r["Curvature_B_meV"])
            fit_error.append(abs(a - y[-1]))
            match(np.sqrt(np.mean((a * x + b * x * (1 - x) - y) ** 2)), r["Fit_RMS_residual_meV"])
    check(max(fit_error) < 0.001, "endpoint approximation")
    for r in rows("6c_selectivity_shift_decomposition"):
        m, s = r["metal"], r["target_state"]
        for key, v in zip(
            [
                "dS_disp_meV",
                "dS_union_meV",
                "dS_orb_meV",
                "host_preparation_shift_meV",
                "total_selectivity_shift_meV",
            ],
            vals[m, s] - vals[m, "Reference"],
            strict=True,
        ):
            match(r[key], v)
    for r in rows("Table3"):
        diff = float(r["S_initial_meV"]) - vals[r["metal"], "Reference"][-1]
        match(diff, r["DeltaS_vs_H_initial_meV"] or 0, 0.0004)
    for r in rows("Pd_Me_pyz"):
        match(
            float(r["ContactGain_meV"]) + float(r["FrameworkRelaxation_meV"]), r["NetResponse_meV"]
        )
    check(len(shifts) == 6 and len(paths) == 11, "incomplete data")
    return dict(
        branch_shifts_meV=shifts,
        component_RMS_A=rms,
        host_fraction_Pd_Pt_percent=[round(min(ratios), 3), round(max(ratios), 3)],
        spin_matrix_pairs=len(blocks),
        max_complex_cross_gas_drift=round(float(max(drift)), 7),
        min_other_branch_cross_gas_distance=round(float(min(separation)), 7),
        max_fitted_endpoint_error_meV=round(float(max(fit_error)), 8),
        pawEDA_endpoints=len(ep),
        complete_paths=9,
        endpoint_only=2,
    )


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2, ensure_ascii=False))
