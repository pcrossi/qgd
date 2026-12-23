# The fine-structure constant — Chapter 16 calculations

[Section 16.1](<../16.1 - The inherited fine structure constant.md>) develops the physical argument. Notes 01–09 use their own equation numbering. Channel normalization and correlation selection are distinct hypotheses.

## From similarity to the electric channel

- [00 — The electromagnetic similarity parameter](00_similarity_and_buckingham.md)
- [01 — From the action to the electric channel](01_action_and_channel.md)
- [02 — Coherent projection and the work of four fibers](02_projection_and_work.md)
- [03 — The chamber, the integrated fiber and relative volumes](03_chamber_and_measure.md)

## From a shared wave to the metrological comparison

- [04 — Five readings of a single wave](04_five_readings.md)
- [05 — What do we integrate for five independent readings?](05_independent_volume.md)
- [06 — How two channels change the integral](06_correlations.md)
- [07 — Does the determinant select degree four?](07_selection.md)
- [08 — What is lost by replacing work with chamber volume?](08_geometric_approximation.md)
- [09 — Metrological comparison and scope](09_comparison.md)

## Scale dependence and exterior response

- [10 — The same geometry at different scales](10_scale_dependence_and_separability.md)
- [11 — One response, different probes](11_dispersion_comparisons.md)
- [12 — Residual cosmological response: elongation and torsion](12_exterior_robin_response.md)
- [13 — Sensitivity to electric normalization](13_sensitivity.md)

## Reproduction

In this directory use Python 3 with the specified [NumPy and SciPy versions](requirements.txt). Run the integration before the metrological comparison:

```bash
python3 -IB scripts/verificar_geometria.py
python3 -IB scripts/verificar_pares.py
OPENBLAS_NUM_THREADS=1 python3 -IB scripts/reproduzir.py
python3 -IB scripts/comparar.py results/pair_degrees.md
OPENBLAS_NUM_THREADS=1 python3 -IB scripts/controles.py
OPENBLAS_NUM_THREADS=1 python3 -IB scripts/dispersao/reproduzir.py
python3 -IB scripts/robin.py
```

The comparison program reads the [archived run](results/pair_degrees.md). For another run, supply a file containing the integration output instead. See the [comparison](results/comparison.md), [modal checks](results/controls.md) and [dispersion results](results/dispersion.md). The checks start from two reduced matrices and do not reconstruct the original Hessian. Program names and raw logs retain their original language for reproducibility.

In the `lean/` subdirectory run `lean FineStructurePairs.lean`. The [certificate](lean/FineStructurePairs.lean) verifies algebraic identities, not physical selection or integration accuracy.
