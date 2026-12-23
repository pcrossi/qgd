# 05 — What do we integrate for five independent readings?

[Note 04](04_five_readings.md) assigned an intensity fraction $X_i$ to each channel. To establish a baseline we retain the readout rule and replace the joint law by uniform product measure on $[0,1]^5$. The volume is a dimensionless mean in units of the force cell of [Note 02](02_projection_and_work.md).

## From five intervals to four factors

Sort $|2X_i-1|$ in descending order, giving $1=y_0\ge y_1\ge\cdots\ge y_5$. The chamber fractions are $F_i=(y_i/y_{i-1})^{6-i}$. With $\ell_i=\ln y_i$, set

$$
m_i=\frac{\sum_{l=1}^i\ell_l+(4-i)\ell_i}{4},
\qquad t_i(d)=(1-d)m_i+d\ell_i .
\tag{16}
$$

The scales interpolate geometrically. At $d=1$ we read $y_i$ directly; at $d=1/5$ the telescoping sum gives $\exp t_i=(F_1\cdots F_i)^{1/5}$. Logarithms apply in the interior; zeros have measure zero for the continuous laws considered here.

To represent four directions without favoring any omission, average the five products of four factors:

$$
D(y,d)=\frac15\sum_{o=1}^5\exp\left(\sum_{i\ne o}t_i(d)\right).
\tag{17}
$$

This averages the fourth-order principal minors of a diagonal scale matrix. Using that response matrix is a mechanical hypothesis. Counting channels does not determine its entries.

## How phase modifies the weight

Let $s_j$ be the fractions $X$ sorted in ascending circular order. From each rank $j$ take the second successor, with $r_j=\cos[2\pi(s_{j+2}-s_j)]$. Draw $(a,b)$ uniformly on the unit disk. For each $r$, the projections $a$ and $a'=ra+\sqrt{1-r^2}\,b$ have correlation $r$. Our readout law is

$$
d=\frac{(1+4a)^2+(1+4a')^2}{50},\qquad
\mathcal W(X)=\frac15\sum_j E_{\rm disco}D(y,d_j),\qquad
V_{\rm ind}=\int_{[0,1]^5}\mathcal W(X)\,d^5X .
\tag{18}
$$

The disk, second successor and contrast 4 are inputs. The denominator ensures $0\le d\le1$. Each projection has zero mean and second moment $1/4$, so $E[d\mid r]=1/5$. Replacing $d$ by that mean inside the exponential would erase the response to fluctuations.

## Deterministic integration

Under product measure the signs are independent and the fractions uniform. Thus $L_l=-\ln(y_l/y_{l-1})$ are independent exponentials of rates $p_l=6-l$. For omission $o$, set $N_l=p_l-\mathbf1_{o\ge l}$. Substituting (16) in (17) and including the interval density gives a product of factors

$$
p_l e^{-q_l(z)L_l},\qquad q_l(z)=p_l+N_l-zN_l(l-1)/4,\qquad z=1-d .
\tag{19}
$$

For an edge with magnitudes $y_i,y_j$, $i<j$, phase depends only on $x=y_i$, $u=y_j/y_i$ and signs: $r=\cos[\pi x(1\pm u)]$. Enumerating 32 sign patterns determines the order of the fractions at each origin. Groups $l\le i$ and $i<l\le j$ enter through the sums $-\ln x$ and $-\ln u$. By partial fractions near $z=0$, each group $G$ of exponentials without numerators has convolution weight $\sum_{l\in G}e^{-q_l s}/\prod_{k\in G\setminus\{l\}}(q_k-q_l)$. The remaining group integrates to factors $1/q_l$. The numerators multiply to 120.

Expand in $z$ before inserting conditional disk moments. Moment $n$ is polynomial in $r$ of degree at most $n$ because angular averaging contracts projection indices in pairs. Through order 40 we use 41 Chebyshev nodes in $r$, 81 angles and 21 Gaussian nodes in squared radius. The last integral in $x,u$ uses Gaussian quadrature with power substitutions and the logarithmic Jacobian. We refine the grids to test convergence.

Before partial fractions the series has nonnegative coefficients. Replacing $z^n$ by 1 only in the tail gives the rational bound

$$
0\le R_N\le G(1)-\sum_{n=0}^N[z^n]G(z),\qquad
G(z)=\frac15\sum_o\prod_l\frac{p_l}{q_l(z)} .
\tag{20}
$$

[Implementation](scripts/volume.py). The bound excludes quadrature and rounding errors. [Note 06](06_correlations.md) retains (18) and changes the joint law.
