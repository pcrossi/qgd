# 06 — Como duas portas alteram a integral

A [leitura](05_volume_independente.md) depende dos cinco X. Mesmo
quando só duas portas são correlacionadas, as outras três continuam
dentro da ordenação e dos menores. O que se expande é a densidade
conjunta, mantendo a função de trabalho fixa.

## Da amplitude à intensidade

Para uma gaussiana complexa própria de variância um, a intensidade I
tem densidade $e^{-I}$ em $I>0$. Os polinômios de Laguerre ordinários
são ortonormais nesse peso. Seu gerador é
$(1-t)^{-1}\exp[-It/(1-t)]$. Para duas amplitudes com covariância K,
a integral gaussiana do produto dos geradores reduz-se a

$$
E\left[\sum_{a,b\ge0} L_a(I_i)L_b(I_j)t^a u^b\right]
=\frac{1}{1-|K|^2tu}.
\tag{21}
$$

De fato, a transformada de Laplace das intensidades é
$1/\det(I+\Sigma D)$, com $\Sigma$ a covariância das amplitudes e
$D=\operatorname{diag}(t/(1-t),u/(1-u))$. Os fatores do gerador
cancelam os denominadores de D. Portanto só sobrevivem graus iguais
nos extremos, mesmo quando K tem sinal negativo.

Cada porta tem dois planos independentes. Condicionando suas
intensidades a uma fração X=x, a soma s tem peso $se^{-s}$.
A projeção no contraste é

$$
\begin{aligned}
P_{ab}(x)&=\int_0^\infty L_a(sx)L_b(s(1-x))se^{-s}\,ds\\
&=\sum_{j=0}^a\sum_{k=0}^b(-1)^{j+k}
\binom aj\binom bk\binom{j+k}j(1+j+k)x^j(1-x)^k .
\end{aligned}
\tag{22}
$$

O fator combinatório vem de integrar $s^{j+k+1}$.
Para m=a+b positivo, defina

$$
B_m=E_{\rm ind}\left[\mathcal W(X)\frac1{10}
\sum_{i<j}\sum_{a+b=m}P_{ab}(X_i)P_{ab}(X_j)\right].
\tag{23}
$$

A simetria de (18) iguala as dez integrais de par. Há cinco lados
e cinco diagonais. Por (21), o volume com apenas contribuições de
suporte dois, somadas em todos os graus, é

$$
V_{\rm pares}=V_{\rm ind}+5\sum_{m\ge1}
(K_1^{2m}+K_2^{2m})B_m .
\tag{24}
$$

Suporte dois significa que só duas portas têm grau não nulo. O grau
total é 2m. Produtos que envolvem três ou mais portas constituem
outros setores, mesmo se tiverem o mesmo grau total.

## As duas paridades do grau quatro

Com $t=2x-1$ e $p=(3t^2-1)/2$, (22) dá
$P_{20}=(p-t)/2$, $P_{02}=(p+t)/2$ e $P_{11}=-p$.
Somando os três produtos de grau local dois:

$$
\mathcal K_4(i,j)=\tfrac32 p_i p_j+\tfrac12 t_i t_j .
\tag{25}
$$

A segunda parcela é ímpar em cada contraste, mas par sob inversão
simultânea. A parte da leitura avaliada em d=1/5 só depende dos
módulos e elimina essa parcela; a segunda sucessora envolve fases
relativas e pode preservá-la. Com (15), a candidata é

$$
\begin{aligned}
V_{(4)}&=V_{\rm ind}+\frac{35}{4096}B_2\\
&=\int_{[0,1]^5}\mathcal W(X)
\left[1+\frac7{8192}\sum_{i<j}\mathcal K_4(i,j)\right]d^5X,\\
C_{(4)}&=V_{(4)}^{1/4},\qquad
\alpha_{(4)}=\frac9{8\pi^4}C_{(4)} .
\end{aligned}
\tag{26}
$$

## Como conferir a integração

O [cálculo dos blocos](scripts/correlacoes.py) integra a parte em
$d=1/5$ por monômios. Para potências $e_i$ dos módulos ordenados,
cada omissão fornece $\prod_l[1+N_l/5+\sum_{i\ge l}e_i/p_l]^{-1}$
por independência das frações. Promediam-se omissões, sinais e
posições das potências. Para o restante, escreva
$k_o=\sum_{i\ne o}(\ell_i-m_i)$ e $v=k_o(d-1/5)$. O termo linear
tem média condicional zero. Multiplica-se o menor em d=1/5 por
$\exp(v)-1-v$ e integra-se o resultado com réplicas Sobol.

A simetria do disco permite usar o primeiro quadrante e um sinal
equiprovável. Com raio quadrado U uniforme e ângulo $\phi$ uniforme
em $[0,\pi/2]$, a rotação para a bissetriz das projeções de (18) dá
$25d=(1\pm4\sqrt{U(1+r)/2}\cos\phi)^2+8U(1-r)\sin^2\phi$.

Para o controle de todos os suportes, a versão de (21) com cinco
portas tem gerador $1/\det[I+(K-I)\operatorname{diag}(t_i)]$.
Expandir o denominador por menores principais e multiplicar a série
inversa por ele determina recursivamente os coeficientes. Convoluem-se
os dois planos até grau oito. A [nota 07](07_selecao.md) compara esse
controle à seleção em (26).
