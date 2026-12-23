# 11 — One response, different probes

We keep the two-pion band of [Note 10](10_scale_dependence_and_separability.md) without refitting across intervals. We distinguish measured differences, theoretical evaluations and coupling values extracted from cross sections.

## Spacelike transfer

For $Q^2=-t>0$ we compare endpoints in GeV². The first row reports $10^5[P(Q_2)-P(Q_1)]/a_0$; the next two give $P(Q_2)-P(Q_1)$ on the inverse coupling scale.

| Experiment | Interval | Extraction | Model |
|---|---|---:|---:|
| [OPAL](https://arxiv.org/abs/hep-ex/0505072) | 1.81–6.07 | 440 ± 78 | 459.98 |
| [L3](https://arxiv.org/abs/hep-ex/0002035) | 2.10–6.25 | 0.78 ± 0.26 | 0.572 |
| L3 | 12.25–3434 | 3.80 ± 1.29 | 3.799 |

The tighter check isolates $\Delta\alpha_{\rm had}=P_{\rm had}/a_0$. [Jegerlehner’s evaluation](https://arxiv.org/pdf/1711.06089#page=4) combines data and QCD.

| Q (GeV) | Dispersive evaluation | Two-pion band and remaining hadronic channels |
|---|---:|---:|
| 2 | 0.006409 ± 0.000063 | 0.006636 |
| 91.1876 | 0.027483 ± 0.000118 | 0.027016 |

The first scale shows an excess and the second a deficit. A single multiplier would need to lie in both [0.95635, 0.97534] and [1.01291, 1.02164]. Adding only positive weight also fails because the spacelike kernel is positive. With the same one-loop leptons the second row gives 129.02784 for the total inverse in the model and 128.96388 when only the hadronic contribution is replaced. The latter is a hybrid check.

## Timelike transfer

For $S=E^2$ above the included resonances, continue $Q^2\to-S-i0$. Use the real part of the subtracted polarization with the principal value of $S/[s(S-s)]$. Each constant continuum of weight $c$ starting at $b$ contributes $c\ln|1-S/b|$. We checked leptons by the Feynman integral and by the spectral representation with analytic pole subtraction. We use published extractions without repeating the electroweak fit.

| E (GeV) | Extracted inverse | Model |
|---|---:|---:|
| [TOPAZ](https://doi.org/10.1103/PhysRevLett.78.424) 57.77 | 128.5 ± 1.8 ± 0.7 | 129.676 |
| [OPAL](https://arxiv.org/pdf/hep-ex/0309053#page=53) 188.6 | 127.1 (+3.8/−3.3) | 128.001 |
| 191.6 | 134.9 (+16.5/−10.7) | 127.978 |
| 195.5 | 131.2 (+6.9/−5.7) | 127.950 |
| 199.5 | 130.3 (+7.2/−5.8) | 127.921 |
| 201.6 | 134.1 (+11.5/−8.5) | 127.906 |
| 204.9 | 122.1 (+5.5/−4.4) | 127.883 |
| 206.6 | 123.4 (+4.0/−3.4) | 127.872 |

The combined OPAL value at 193.2 GeV, 127.4 (+2.1/−2.0), reuses the seven rows and earlier data. The reduction gives 127.966; setting transmission to 2/3 gives 129.169. Experimental uncertainties allow both. We provide neither a global fit nor a full model uncertainty estimate. The timelike resonance region itself requires widths and the imaginary part.

## Reproduction and scope

From this directory, with Python, NumPy and SciPy as in the [requirements](requirements.txt):

~~~sh
python3 -IB scripts/dispersao/reproduzir.py
~~~

The [runner](scripts/dispersao/reproduzir.py) prints the [13 recorded checks](results/dispersion.md) in Markdown. Each heading links to its code. Electronic hydrogen and muonium routines print 2S minus 2P; muonic hydrogen and shell routines use 2P minus 2S. The seven final timelike rows give energy, calculated inverse and deviation in units of the experimental error on the corresponding side.

Tests include identities, quadrature refinement and phenomenological comparisons (classes 1–3 and 6). Pair cost is a sensitivity variation; Robin uses the reference by construction (inverse calibration). The timelike test tightens tolerance from 1e-8 to 1e-11 and requires an inverse difference below 2e-7. The spacelike hadronic test compares 1e-8 and 1e-12. These checks address integration, not physical error.

A fixed cosmological reference allows a resolution-dependent response. Exact separation of dispersion and background state still depends on the spectrum. Agreement over the LEP intervals neither removes the hadronic discrepancy nor derives the spectrum from the action.
