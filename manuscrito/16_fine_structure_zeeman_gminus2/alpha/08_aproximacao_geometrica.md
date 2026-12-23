# 08 — Quanto se perde ao substituir o trabalho pelo volume da câmara?

A [nota 03](03_camara_e_medida.md) integrou uma medida angular. A
[nota 06](06_correlacoes.md) integrou uma função de trabalho na presença
de correlações. Para comparar os dois cálculos, fixamos a carta de
meias-fases, a unidade de esforço e o projetor da [nota 02](02_projecao_e_trabalho.md).
Mudar apenas a escala da carta alteraria o volume bruto da câmara.

## A compensação observada

Defina o déficit de volume da referência independente e o incremento
do setor de pares de quarto grau por

$$
D_0=V_{\rm cam}-V_{\rm ind},\qquad
D_4=\frac{35}{4096}B_2,\qquad
\delta V=D_4-D_0 .
\tag{28}
$$

A primeira diferença usa a câmara orientada, $V_{\rm cam}=\pi^5/1920$.
A segunda parcela é calculada sem essa entrada, por (22)–(26). A
[execução de referência](resultados/reproducao.md) fornece, em unidades
de um milionésimo de volume:

| Grandeza | Valor |
|---|---:|
| Déficit $D_0$ | 30,5288224 |
| Incremento $D_4$ | 30,9408403 |
| Excesso $\delta V$ | 0,4120179 |

O incremento excede o déficit em cerca de 1,35% do próprio déficit.
Como ambos são pequenos diante do volume da câmara, o excesso representa
apenas 2,585 partes por milhão desse volume.

## Passagem à raiz quarta

Na mesma unidade de resposta, sejam $C_{\rm geom}=V_{\rm cam}^{1/4}$,
$x=\delta V/V_{\rm cam}$ e $y=C_{(4)}/C_{\rm geom}-1$. Para $x>-1$,
pela raiz positiva,

$$
\frac{\alpha_{(4)}}{\alpha_{\rm geom}}
=\frac{C_{(4)}}{C_{\rm geom}}=(1+x)^{1/4},\qquad
\alpha_{\rm geom}=\frac9{8\pi^4}\left(\frac{\pi^5}{1920}\right)^{1/4}.
\tag{29}
$$

O fator comum de projeção cancela. A identidade exata
$x-4y=y^2(6+4y+y^2)$ está verificada, após substituir x, em
[Lean](lean/FineStructurePairs.lean), teorema `fourthRootResidual`.
Para o sinal observado, $x\ge0$, a segunda derivada de
$(1+x)^{1/4}$ é $-3(1+x)^{-7/4}/16$. Pelo resto de Taylor,

$$
0\le \frac{x}{4}-y\le\frac{3x^2}{32}.
\tag{30}
$$

Com os valores centrais, $x=2,58504387\times10^{-6}$ e
$y=6,46260342\times10^{-7}$. A substituição pela fórmula geométrica
omite uma correção de 0,6463 ppm em C, relativa a $C_{\rm geom}$.
Já reter o termo linear deixa um erro relativo à mesma base inferior
a $6,27\times10^{-13}$. Para o inverso do acoplamento, o fator exato
é $1/(1+y)$.

A cota controla a expansão **depois de conhecido o resíduo**.
Para deduzir uma lei de homogeneização seria preciso obter da dinâmica
uma família de estados em que $D_4-D_0$ se torne pequeno de forma
controlada. A comparação atual quantifica a aproximação para o
ensemble escolhido. A [nota 09](09_comparacao.md) compara ambas as
expressões com uma referência externa.
