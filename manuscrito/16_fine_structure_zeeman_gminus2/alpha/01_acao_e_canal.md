# 01 — Da ação ao canal elétrico

Se duas cargas forem afastadas numa região onde a resposta é linear,
o coeficiente da energia de interação mede simultaneamente a carga
escolhida como unidade e a resposta do meio. Para comparar uma
construção geométrica com essa experiência, precisamos fixar primeiro
qual corrente representa uma unidade de carga. Reescalar o potencial
sem acompanhar a corrente mudaria a constante inferida.

## O que varia

Partimos da ação da Geometrodinâmica Quântica, com $n=4$:

$$
\begin{aligned}
\mathcal S&=\int_\gamma\left[\int_{\mathcal M_{\mathbb C}}
\frac{\hbar}{\Lambda_C^2}
\left\{\tau\left(R_B+g^{\mu\bar\nu}\partial_\mu f
\partial_{\bar\nu}\bar f\right)+\frac{f+\bar f}{2}-n\right\}
\mathcal U\sqrt{\det g}\,d^{2n}z\right]\frac{d\tau}{\tau},\\
R_B&=R_{\rm LC}-\tfrac14 H_{ABC}H^{ABC},\qquad
H=d_J^c\omega,\qquad \omega(X,Y)=g(JX,Y).
\end{aligned}
\tag{1}
$$

Aqui $g$ é a métrica hermitiana, $J$ a estrutura complexa e $R_{\rm LC}$
o escalar de Levi-Civita. A contração de H usa todos os índices, sem
divisor fatorial. A constante $\Lambda_C$ fixa a escala da ação.
Escrevemos $f=-\ln\rho+iS_R/\hbar$, com $\rho>0$ na seção real,
e $\mathcal U=\rho/(4\pi z_\tau)^4$. O parâmetro $\tau$ percorre o
contorno orientado $\gamma$; $z_\tau$ é a variável complexa do contorno.
A média probabilística abaixo é feita em seção positiva. Na variação
de (1) participam o peso, a métrica e a torção induzida.

O domínio local é $\mathbb R^4\times T^4$. Usaremos $S^3\times T^5$
como representante cosmológico compacto, sem bordo, com um ciclo de
relógio e quatro ciclos internos na carta escolhida. A média angular
trata de uma população estacionária. Um cálculo de propagação exigiria
ainda dados temporais e o contorno causal do modo. Aqui examinamos
a normalização no limite estático, sem condições iniciais de pulso.

## Como a resposta entra na medida

Escolha um gerador primitivo $\xi_Q$ de período $2\pi$ e fixe a unidade
da corrente pelo caráter de enrolamento um. O deslocamento horizontal
$dy^m+\xi_Q^m A_a dx^a$ leva a derivada externa a
$\partial_a-A_a\xi_Q^m\partial_m$. Em uma fase de caráter unitário,
$\xi_Q^m\partial_m$ atua por $i$. Essa escolha fixa a referência de
$A$; supomos que esse caráter é transportado até a corrente local sem
perda lateral e com o mesmo pareamento entre fonte e resposta.

Em um fundo estacionário admissível, considere a segunda variação
com vínculos e períodos fixos. No setor de resposta de interesse,
sejam $v a$ a perturbação elétrica de amplitude a, com direção v
normalizada, e y os canais que podem reagir. Denote por Z os blocos
da forma quadrática nesse setor. A equação de estação interna e sua
substituição dão

$$
Z_{\perp\perp}y=-Z_{\perp Q}va,\qquad
Z_Q^E=v^T(Z_{QQ}-Z_{Q\perp}Z_{\perp\perp}^{-1}Z_{\perp Q})v .
\tag{2}
$$

A inversão pressupõe domínio e condições de contorno comuns,
compatibilidade da fonte com os modos nulos e inversibilidade no
complemento escolhido. Basta estacionar y; não se exige mínimo da
ação completa. A equação é condicional ao fundo e à identificação
do coeficiente elétrico. Uma Hessiana estática isolada não determina
o propagador temporal.

Em unidades racionalizadas $\hbar=c=1$, suponha a redução local
eletrostática com coeficiente positivo $Z_Q^E$ constante e potencial
nulo no infinito. Para fonte unitária, o fluxo por uma esfera de raio r
vale $-4\pi r^2 Z_Q^E\partial_r\Phi=1$. Logo $\Phi=1/(4\pi Z_Q^E r)$.
O coeficiente adimensional da interação entre cargas unitárias é

$$
\alpha_E=\frac{1}{4\pi Z_Q^E}.
\tag{3}
$$

A esfera e o infinito pertencem ao limite local idealizado. Esse
argumento fixa a convenção de leitura; o cálculo cosmológico ainda
deve fornecer a intensidade. Essa é a conexão com o manuscrito,
capítulo 16, §16.1, sobre a constante herdada.

[02 — Como uma resposta de quatro componentes entra nesse coeficiente](02_projecao_e_trabalho.md)
