# 03 — A câmara, a fibra eliminada e os volumes relativos

A [razão de volumes mecânicos](02_projecao_e_trabalho.md) tem quatro
direções. O domínio cosmológico tem cinco ciclos. Para entender a
diferença, conservaremos a medida do quinto ciclo até o fim da integração.

## Quais configurações são equivalentes?

Admitimos uma rede toroidal de Gram $c_T^2 I_5$, com $c_T>0$, e medida
angular uniforme. Cada ângulo $\theta_i$ tem período $2\pi$. As
meias-fases centradas $x_i=\theta_i/2$ pertencem a $[-L,L)$,
$L=\pi/2$. O volume angular bruto é $\pi^5$. O fator dimensional do
Gram é retirado na escolha da carta angular; em coordenadas físicas
o volume teria ainda o fator $(2c_T)^5$.

Uma automorfia linear inteira da rede que preserve o Gram tem colunas
inteiras ortonormais. Cada coluna possui exatamente uma entrada não nula,
igual a ±1. Para a média da câmara adotamos $\Gamma=W(D_5)$:
permitimos todas as permutações e exigimos que o produto dos cinco
sinais seja positivo. O quinto sinal é determinado pelos outros quatro:

$$
|\Gamma|=2^4\,5!=1920.
\tag{7}
$$

O ensemble identifica também os rótulos transportados da estrutura
complexa, do relógio e da fonte. Se o relógio orientado tiver de ficar
fixo como vetor, só restam $2^3\,4!=192$ transformações antes de outros
vínculos. Portanto (7) exige declarar o que acompanha a mudança de
referencial. Como controle, fixar a orientação total e a de $S^3$
exigiria determinante positivo no toro. Nesse caso o produto dos sinais
é a paridade da permutação. Essa convenção alternativa, usada nas versões
anteriores do pacote, tem a mesma ordem e dá o mesmo volume; só as
960 transformações de permutação par são comuns às duas realizações.

Fora de empates e zeros, ordenar os módulos fixa a permutação. Tornar
positivas as quatro primeiras entradas fixa quatro sinais; o último
garante a paridade das inversões. O estabilizador é trivial. As faces excepcionais
têm medida zero. Obtemos o representante único

$$
\mathcal C=\{L\ge x_1\ge x_2\ge x_3\ge x_4\ge |x_5|\}.
\tag{8}
$$

## Integração da fibra

Fixadas as quatro primeiras coordenadas, a quinta percorre comprimento
$2x_4$. A medida projetada é $2x_4\,d^4x$. Integrando sucessivamente
em $x_4,x_3,x_2,x_1$ obtemos $x_3^2,x_2^3/3,x_1^4/12,L^5/60$.
Portanto

$$
V_{\rm cam}=\frac{L^5}{60}=\frac{\pi^5}{1920},
\qquad \Pr(\mathcal C)=\frac1{1920}.
\tag{9}
$$

O primeiro número usa a carta declarada. O segundo permanece o mesmo
sob reparametrização com a medida transportada.

## As quatro variáveis uniformes

Dado $x_{i-1}$, a fração do volume restante abaixo de $x_i$ é uma
potência, porque todas as coordenadas ainda livres escalam com o
mesmo limite. Com $x_0=L$:

$$
F_i=(x_i/x_{i-1})^{6-i},\quad i=1,\ldots,4,\qquad
F_5=|x_5|/x_4 .
\tag{10}
$$

O jacobiano triangular das quatro primeiras é o produto das diagonais
$(6-i)x_i^{5-i}/x_{i-1}^{6-i}$, ou seja, $120x_4/L^5$. Assim

$$
2x_4\,d^4x=V_{\rm cam}\,d^4F .
\tag{11}
$$

Condicionalmente, $F_5$ é uniforme e o sinal de $x_5$ é equiprovável.
A independência das cinco frações vale para a referência uniforme da
câmara. Se as leituras vêm de uma mesma onda, ordenar seus módulos
ainda define (10), mas a lei resultante deve ser recalculada.

A uniformização exata em (11) permite comparar medidas. Para igualar
(9) a (6) falta que a resposta física transporte a célula de esforços
para essa medida na mesma régua. A [nota 04](04_cinco_leituras.md)
constrói uma lei correlacionada para investigar essa passagem.
