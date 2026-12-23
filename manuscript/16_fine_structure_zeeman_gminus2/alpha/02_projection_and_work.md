# 02 — Coherent projection and the work of four fibers

The laboratory measures one coefficient in [Note 01](01_action_and_channel.md). How can internal deformations produce it? Consider four dimensionless amplitudes $\xi$ and conjugate forces $F$ in a common unit of work. For relative elongation $\delta\ell/\ell$, the conjugate is longitudinal force times $\ell$. Then $F^T\delta\xi$ measures virtual work.

## A scalar readout

In dual orthonormal bases fixed before averaging, assume $\xi=\mathsf C_E F$. If sign reversals and permutations cancel cross terms and equalize diagonal entries, the mean response is $C_E I_4$. Isotropy under $SO(4)$ suffices: half turns in coordinate planes cancel off-diagonal entries and quarter turns equalize diagonal entries. This concerns the four physical channels. Symmetry of five angles alone does not establish this representation. The mean inverse stiffness may also differ from the inverse mean stiffness.

Source and detector share a unit axis $n$. For $u\in S^3$ each torsional direction contributes $(n\cdot u)^2/\pi^2$ in the projective convention of §16.1 and the Einstein mean note. The three signs and phases agree. We take this probe normalization as input. The source profile is

$$
F(u)=j(u)n,\qquad j(u)=\frac{3}{\pi^2}(n\cdot u)^2.
\tag{4}
$$

By isotropy take $n=e_1$. Let $A,B$ be the normalized surface averages of $u_1^4,u_1^2u_2^2$. Rotating $e_1$ to $(e_1+e_2)/\sqrt2$ gives $4A=2A+6B$ since odd powers average to zero. Squaring $\sum_i u_i^2=1$ gives $4A+12B=1$. Thus $A=1/8$ and $B=1/24$. The sphere volume $2\pi^2$ already divides the integral.

$$
\mathcal P_{\rm iso}=\langle j^2\rangle=\frac9{8\pi^4},\qquad
\langle F^T\xi\rangle=\mathcal P_{\rm iso} C_E .
\tag{5}
$$

The last equality requires a common scalar response or a constant scalar conditional mean given $u$. If orientation and susceptibility correlate, both must stay inside the integral. Independent uniform phases would give 3 instead of 9 in the numerator.

The final pairing is twice the work accumulated during a linear ramp: $\int_0^1 (sF)^T\mathsf C_E F\,ds=F^T\xi/2$. Identifying (5) with (3) requires preservation of the bilinear normalization. This is the assumption behind $\alpha_E=\mathcal P_{\rm iso}C_E$.

## Which volume?

The linear map multiplies the finite positive volume of a force cell by $|\det\mathsf C_E|$. For a positive scalar response,

$$
\frac{\operatorname{Vol}_\xi(\mathsf C_E\,\mathcal B)}
{\operatorname{Vol}_F(\mathcal B)}=C_E^4.
\tag{6}
$$

Changing units requires transforming both volume elements. This ratio differs from the volume of a single fixed-work ellipsoid, which scales as the square root of the determinant. For an anisotropic response the directional mean of $n^T\mathsf C_E n$ equals the trace divided by four. For positive eigenvalues it equals their geometric mean only if they coincide.

Which angular measure represents (6)? [Note 03](03_chamber_and_measure.md) constructs the measure before assigning it a mechanical meaning.
