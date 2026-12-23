# 10 — The same geometry at different scales

Does a probe-scale dependence of the electric response require a change in the cosmological reference? This supplement to the [reference comparison](09_comparison.md) tests effective reductions in local measurement space assuming transport of the charge unit and clock. The fundamental action is unchanged.

## Three experiments on the same material

In a dielectric we can vary probe frequency or wavelength while keeping the sample in the same state. We can also hold the probe fixed and vary temperature or residual stress. Finally, we can change the charge distribution producing the field. The first experiment measures **dispersion**, the second tests **the state of the medium**, and the third changes **the source**. We apply this distinction below. Spacelike momentum transfer differs from varying frequency alone.

## What separates?

For background $B$ write $A_B(Q)=1/\alpha_{\rm ef}(-Q^2;B)=4\pi Z_Q(-Q^2;B)$, with $Q^2\ge0$, $a_B=A_B(0)$ and $P_B(Q)=a_B-A_B(Q)$. For reference background 0,

$$
A_B(Q)=a_0+(a_B-a_0)-P_B(Q).
$$

This decomposition is an identity. Additive separation requires the same difference between resolutions in both backgrounds, $P_B=P_0$. Factorization into separate functions of background and $Q$ requires $P_B/a_B=P_0/a_0$. The conditions differ even in linear response.

In the Robin test $a_B/a_0=\det(I+\mathsf D_B)^{1/4}$ with relative exterior stiffness $\mathsf D_B$. We use the fourth-degree value $a_0=137.035993887$ and calibrated $a_B=137.035999177$. Retaining the pair spectrum with the electronic excitation cost gives:

| Q | Reference inverse | Robin inverse | Absolute relative difference between product and sum (ppb) |
|---|---:|---:|---:|
| 0 | 137.035993887 | 137.035999177 | 0 |
| 1 MeV | 136.922740702 | 136.922745992 | 0.032 |
| 1 GeV | 133.405279941 | 133.405285231 | 1.051 |
| 10 GeV | 130.932117493 | 130.932122783 | 1.800 |
| 91.1876 GeV | 127.998421142 | 127.998426432 | 2.726 |

The absolute inverse difference between prescriptions is $(a_B-a_0)P_0/a_0$. Removing the excitation cost only from the correlated contribution changes $P$ by 0.0529563 in the last row. Robin response does not determine this cost. We must check whether the background shifts thresholds before separating effects. The light-threshold model used here fails the atomic test below.

## From a mode population to dispersion

The remaining tests retain the historical geometric reference $a_0=137.036082448\ldots$ to reproduce the original calculations. In natural units with masses in GeV, subtract the polarization at zero:

$$
P(Q)=\int \rho(s)\frac{Q^2}{s(s+Q^2)}\,ds,\qquad
\rho_m(s)=\frac{v(3-v^2)}{6\pi},\quad v=\sqrt{1-4m^2/s},\quad s\ge4m^2.
$$

The pair kernel is an input. The lepton spectrum includes electron, muon and tau. Initially a projector $I-uu^\dagger$ retains two relative modes out of three. Applied to the normalized current $I/\sqrt3$, it yields inclusive weight $2/3$, split into coherent return $4/9$ and fluctuations $2/9$. Only in the latter do we replace $s$ in the kernel by $(\sqrt s+\Delta)^2$, preserving the measure. The electronic cost gives 127.99851 at 91.1876 GeV. Proximity to 128 does not validate the model.

The hadronic alternative uses five vector resonances and a continuum, replacing the first pole with a two-pion band. The “peak and charge” variant preserves the form factor at zero and calibrates the resonance height. The tables use unit transmission and a unit continuum onset factor. Masses and widths are external inputs ([Table II](https://arxiv.org/abs/0907.5310)); the band width is 0.1474 GeV. This spectrum was not extracted from the action Hessian.

## What does the source change?

The atom is highly sensitive to $\int\rho(s)ds/s^2$. A spurious light threshold has a large effect even when high-energy results look plausible. We use first-order perturbation theory with normalized Coulomb states regular at the origin and zero potential at infinity. The table reports 1S for hydrogen and 2P minus 2S for muonic hydrogen.

| Hadronic contribution | H 1S (kHz) | Muonic hydrogen (meV) |
|---|---:|---:|
| Light thresholds, transmission 2/3 without excitation cost | −238617.41 | 227.80405 |
| Two pions and remaining channels | −3.46667 | 0.011479 |
| Theoretical reference | −3.40 ± 0.07 | 0.0113 ± 0.0003 |

References: [hydrogen](https://arxiv.org/abs/nucl-th/9812053) and [muonic hydrogen](https://arxiv.org/pdf/physics/9906002#page=10). These are calculated contributions, not measurements of the full spectrum. Even without a proton the band gives −3.42244 kHz in muonium 1S. Subtracting the muonium contribution weighted by the cubed reduced-mass ratio removes nearly all of it while preserving the proton size correction.

For a shell of radius $R$ the electric finite-size contribution to 2P minus 2S is $-\alpha k^3R^2e^{-kR}/12$, with $k=\mu\alpha$. The potential difference is $\alpha(1/r-1/R)$ inside and zero outside. At 0.84 fm the shell gives −3.65651 meV in muonic hydrogen versus −3.65174 meV for a dipole of equal radius. Three equally spaced contributions of equal weight give the same mean amplitude as the shell. The mean intensity distinguishes pairs. For an equilateral triangle the variance starts at $(QR)^4/180$. This momentum power does not identify the correlation order of Note 06.

We separate contributions by construction. The comparison omits a joint solution for dynamic proton response, polarizability, recoil beyond reduced mass and two-photon exchange.

[Accelerator comparisons and reproduction](11_dispersion_comparisons.md).
