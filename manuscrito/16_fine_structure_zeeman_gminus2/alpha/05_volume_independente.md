# 05 — O que se integra quando as cinco leituras são independentes?

A [nota 04](04_cinco_leituras.md) forneceu uma fração de intensidade
$X_i$ por porta. Antes de perguntar o que as correlações mudam, precisamos
calcular a resposta de referência. Mantemos o mesmo procedimento de
leitura e substituímos a lei conjunta pela medida produto uniforme
em $[0,1]^5$. O volume resultante é uma média adimensional. Sua unidade
é a da célula de esforços adotada na [nota 02](02_projecao_e_trabalho.md).

## Dos cinco intervalos a quatro fatores

Ordene os cinco módulos $|2X_i-1|$ em ordem decrescente, obtendo
$1=y_0\ge y_1\ge\cdots\ge y_5$. As frações da câmara são
$F_i=(y_i/y_{i-1})^{6-i}$. Com $\ell_i=\ln y_i$, tome

$$
m_i=\frac{\sum_{l=1}^i\ell_l+(4-i)\ell_i}{4},
\qquad t_i(d)=(1-d)m_i+d\ell_i .
\tag{16}
$$

A interpolação é geométrica nas escalas. Em $d=1$ lê-se diretamente
$y_i$; em $d=1/5$ a soma telescópica dá
$\exp t_i=(F_1\cdots F_i)^{1/5}$. Os logaritmos são usados no interior;
os zeros têm medida nula nas leis contínuas consideradas.

Para representar quatro direções sem privilegiar a omitida, definimos
a média dos cinco produtos de quatro fatores:

$$
D(y,d)=\frac15\sum_{o=1}^5\exp\left(\sum_{i\ne o}t_i(d)\right).
\tag{17}
$$

É a média dos menores principais de ordem quatro de uma matriz
diagonal de escalas. Adotar essa matriz para a resposta constitui
uma hipótese mecânica. A contagem das portas não determina seus elementos.

## Como a fase modifica o peso

A ordem na circunferência é a dos X crescentes, denotados $s_j$,
com índices cíclicos. Em cada origem j lemos a segunda sucessora,
com $r_j=\cos[2\pi(s_{j+2}-s_j)]$. Adotamos como variável auxiliar um
ponto $(a,b)$ uniforme no disco unitário. Para cada r, as projeções
$a$ e $a'=ra+\sqrt{1-r^2}\,b$ têm correlação r. A lei de leitura escolhida é

$$
d=\frac{(1+4a)^2+(1+4a')^2}{50},\qquad
\mathcal W(X)=\frac15\sum_j E_{\rm disco}D(y,d_j),\qquad
V_{\rm ind}=\int_{[0,1]^5}\mathcal W(X)\,d^5X .
\tag{18}
$$

O disco, a segunda sucessora e o contraste 4 são dados da redução.
O denominador garante $0\le d\le1$. Como cada projeção tem média zero
e segundo momento $1/4$, $E[d\mid r]=1/5$. Substituir d por essa média
dentro da exponencial apagaria a resposta às flutuações.

## Integração determinística

Na referência produto, os sinais são independentes e as frações
uniformes. Assim $L_l=-\ln(y_l/y_{l-1})$ são exponenciais independentes
de taxas $p_l=6-l$. Fixada a omissão o, defina
$N_l=p_l-\mathbf1_{o\ge l}$. Substituindo (16) em (17) e incluindo
a densidade dos intervalos, o integrando de cada omissão é produto de

$$
p_l e^{-q_l(z)L_l},\qquad q_l(z)=p_l+N_l-zN_l(l-1)/4,\qquad z=1-d .
\tag{19}
$$

Para uma aresta com módulos $y_i,y_j$, $i<j$, a fase só depende de
$x=y_i$, $u=y_j/y_i$ e dos sinais: $r=\cos[\pi x(1\pm u)]$.
Enumerar os 32 sinais determina a ordem dos X para cada origem.
Os grupos $l\le i$ e $i<l\le j$ entram por suas somas de intervalos,
$-\ln x$ e $-\ln u$. Para cada grupo G, a convolução das exponenciais
sem os numeradores tem densidade de peso
$\sum_{l\in G}e^{-q_l s}/\prod_{k\in G\setminus\{l\}}(q_k-q_l)$,
por frações parciais em torno de $z=0$. O grupo restante integra-se
por fatores $1/q_l$. O produto dos numeradores é 120.

Expandimos em z antes de inserir os momentos condicionais do disco.
O momento de ordem n é polinomial em r de grau no máximo n:
na média angular, os índices dos vetores de projeção se contraem
aos pares. Para ordem máxima 40, usamos 41 nós de Chebyshev em r,
81 ângulos e 21 nós de Gauss no raio quadrado. A última integral
em x e u usa Gauss com substituição por potências, incluindo o
jacobiano logarítmico. Aumentamos as grades para aferir convergência.

A série antes das frações parciais tem coeficientes não negativos.
Substituir $z^n$ por 1 apenas na cauda fornece a cota racional

$$
0\le R_N\le G(1)-\sum_{n=0}^N[z^n]G(z),\qquad
G(z)=\frac15\sum_o\prod_l\frac{p_l}{q_l(z)} .
\tag{20}
$$

[Implementação](scripts/volume.py). A cota não inclui erro de quadratura
nem arredondamento. A [nota 06](06_correlacoes.md) mantém (18) e muda
a lei conjunta das portas.
