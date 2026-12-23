# Modal response checks

[Overview](../index.md) · [Program](../scripts/controles.py) · [Grid 4 × 10](../scripts/modal_4.json) · [Grid 5 × 12](../scripts/modal_5.json)

Run with NumPy and SciPy in an isolated copy of the scripts directory:

`OPENBLAS_NUM_THREADS=1 python3 -IB scripts/controles.py`

## Inputs

Each file contains the grid, reference frequency, five spatial maps $L$ of size 4 × 12 before phase application and the response matrix $M$. The modal reduction retains four metric channels and two scalar profile fields. The matrix represents the Schur sum $-\sum_j T_j^\top H_j^+T_j$ over degrees 2 and 4 with a relative pseudoinverse cutoff of $10^{-8}$. The reduced operators are **inputs**. Reproduction begins after elimination and does not verify their derivation from the action.

For twelve real modes, symmetry reduces 144 ordered products to 78 pairs $0\le i\le j<12$ in lexicographic order. The symmetric matrix of order 78 is stored by rows of its upper triangle (3081 numbers). The program’s absolute spectral cutoff of $10^{-10}$ applies to response reconstruction, not the earlier pseudoinverse.

## Reading the checks

- D (direct evaluation and consistency): the same pairing per side permits different volume ratios.
- E (consistency): 800 points identify symmetries and 400 check generators. Dimensions refer to the modal model.
- F (convergence): 2048 Sobol states, seed 58000, amplitude 0.1; compare return in 10 and 20 steps. Norm conservation need not imply individual return.
- G (consistency and convergence): 12 replicates per resolution. SE is the standard error of the slope across replicates, not experimental uncertainty.

These checks do not recalculate the fine-structure constant.

## Isolated run output

```text
D: c, pairing per side, ratio 1/2 1 1/16
D: c, pairing per side, ratio 1 1 1
D: c, pairing per side, ratio 2 1 16
grid 4 nu 0.026920307089624538
E: orthogonal, canonical, center, residual 19 11 2 1.5890380442138037e-15
F: steps, median, aligned, norm error 10 0.027552303385457833 0.027359129783231476 2.0516921495072893e-13
F: steps, median, aligned, norm error 20 0.027552303385408483 0.027359129783193756 1.2656542480726785e-14
F: max discrepancy 3.275460936653966e-11
grid 5 nu 0.026920307089624156
E: orthogonal, canonical, center, residual 19 11 2 3.0950922705851036e-16
F: steps, median, aligned, norm error 10 0.027372050654408956 0.027096930827906304 1.7574830479816228e-13
F: steps, median, aligned, norm error 20 0.027372050654431844 0.027096930827908226 1.0880185641326534e-14
F: max discrepancy 2.5465768511212353e-11
G: power, slope, SE 13 -7.794078557090093e-05 2.8251851532086614e-06
G: power, slope, SE 16 -8.002125260022275e-05 6.394528709790074e-07
```
