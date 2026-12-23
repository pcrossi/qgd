# 00 — O número de similitude eletromagnético

Consideremos as grandezas $(e,\hbar,c,\epsilon_0)$ no regime eletromagnético local. Suas dimensões em massa, comprimento, tempo e carga são

$$
[e]=Q,\qquad
[\hbar]=ML^2T^{-1},\qquad
[c]=LT^{-1},\qquad
[\epsilon_0]=M^{-1}L^{-3}T^2Q^2.
$$

A matriz dimensional tem posto três. Pelo teorema dos $\Pi$ de [Buckingham](https://doi.org/10.1103/PhysRev.4.345), há um único grupo adimensional independente para essas quatro grandezas, que podemos escolher como $e^2/(\epsilon_0\hbar c)$. Multiplicar essa razão por qualquer número puro preserva o cancelamento das dimensões. Como escolher, então, a normalização que corresponde à interação entre duas cargas?

Em unidades SI, a lei de Gauss fornece essa normalização. Pela simetria esférica do campo de uma carga pontual $e$ no vácuo, o fluxo elétrico $e/\epsilon_0$ distribui-se uniformemente sobre uma esfera de área $4\pi r^2$. Daí vem o fator $1/(4\pi)$ na lei de Coulomb e, com ele, na definição da constante de estrutura fina:

$$
\alpha=\frac{e^2}{4\pi\epsilon_0\hbar c}.
$$

Com essa normalização, $\alpha$ compara diretamente duas escalas de energia. Para duas cargas elementares separadas por uma distância $r$, o módulo da energia de interação coulombiana é $E_C(r)=e^2/(4\pi\epsilon_0r)$. Comparando-o com a escala de ação e propagação $E_g(r)=\hbar c/r$, obtemos

$$
\frac{E_C(r)}{E_g(r)}=\alpha.
$$

A distância cancela porque as duas energias têm a mesma dependência em $r$ nesse limite. Uma leitura semelhante aparece na análise de [Sommerfeld sobre a estrutura fina do hidrogênio](https://physics.nist.gov/cuu/Constants/alpha.html). No modelo de Bohr, com o núcleo em repouso, a mesma constante compara a velocidade $v_1$ do elétron na primeira órbita circular com a velocidade da luz: $\alpha=v_1/c$.

## Posto e normalização

Na ordem $(e,\hbar,c,\epsilon_0)$, com linhas $(M,L,T,Q)$, a matriz dimensional é

$$
D=
\begin{pmatrix}
0&1&0&-1\\
0&2&1&-3\\
0&-1&-1&2\\
1&0&0&2
\end{pmatrix}.
$$

O vetor $(2,-1,-1,-1)^T$ pertence ao núcleo, portanto o posto é no máximo três. O menor formado pelas linhas $(M,L,Q)$ e colunas $(e,\hbar,c)$ tem determinante $1$, portanto o posto é exatamente três e o núcleo tem dimensão um. Os monômios adimensionais são, assim, potências de $e^2/(\epsilon_0\hbar c)$.

## A analogia com Reynolds

O número de Reynolds compara dois mecanismos concorrentes. Na GDQ a analogia consiste em perguntar como a deformação associada à carga se compara à resposta do meio. No [capítulo 4](../../04_action_consistency/notes/ausencia_polo_landau_u1.md), a identificação de uma razão elástica e torsional com $\alpha$ entra como hipótese de equilíbrio radial. Usá-la para determinar novamente $\alpha$ seria circular. Aqui a análise dimensional indica qual razão investigar; o [canal elétrico](01_acao_e_canal.md) fornece a normalização física.
