# 10 — A mesma geometria em diferentes escalas

Suplemento à [comparação da referência](09_comparacao.md). A pergunta é se a dependência da resposta elétrica com a escala da sonda exige mudar a referência cosmológica. Os cálculos comparam reduções efetivas no espaço de medida local, sob a hipótese de transporte da unidade de carga e do relógio. Não se acrescentou termo fundamental à ação.

## Três experiências com o mesmo material

Num dielétrico podemos variar a frequência ou o comprimento de onda da sonda mantendo a amostra no mesmo estado. Podemos também conservar a sonda e modificar a temperatura ou a tensão residual do material. Finalmente, podemos trocar a distribuição de carga que produz o campo. A primeira operação mede **dispersão**, a segunda investiga **o estado do meio** e a terceira muda **a fonte**. A mesma distinção organiza os testes abaixo. Uma transferência espacial de momento não equivale a variar apenas a frequência.

## O que é separável?

Para um fundo B, escrevemos $A_B(Q)=1/\alpha_{\rm ef}(-Q^2;B)=4\pi Z_Q(-Q^2;B)$, com $Q^2\ge0$, $a_B=A_B(0)$ e $P_B(Q)=a_B-A_B(Q)$. Para o fundo de referência 0,

$$
A_B(Q)=a_0+(a_B-a_0)-P_B(Q).
$$

Essa decomposição é uma identidade. A hipótese física de separação aditiva exige que a diferença entre duas resoluções seja a mesma em ambos os fundos, ou seja, $P_B=P_0$. Já a fatoração em uma função do fundo e outra apenas de Q exige $P_B/a_B=P_0/a_0$. As condições são distintas mesmo em resposta linear.

No teste de Robin, $a_B/a_0=\det(I+\mathsf D_B)^{1/4}$ com $\mathsf D_B$ a rigidez exterior relativa. Usamos aqui $a_0=137{,}035993887$ do quarto grau e $a_B=137{,}035999177$ calibrado. Mantendo o espectro do par com custo eletrônico, obtemos:

| Q | Inverso de referência | Inverso com Robin | Diferença relativa entre produto e soma (ppb, módulo) |
|---|---:|---:|---:|
| 0 | 137,035993887 | 137,035999177 | 0 |
| 1 MeV | 136,922740702 | 136,922745992 | 0,032 |
| 1 GeV | 133,405279941 | 133,405285231 | 1,051 |
| 10 GeV | 130,932117493 | 130,932122783 | 1,800 |
| 91,1876 GeV | 127,998421142 | 127,998426432 | 2,726 |

A diferença absoluta dos inversos é $(a_B-a_0)P_0/a_0$ entre as duas prescrições. Retirar o custo de excitação só na parcela correlacionada altera $P$ em 0,0529563 na última linha. A reação de Robin não determina esse custo. A experiência mostra por que se deve conferir se o fundo desloca os limiares antes de aplicar a separação. O modelo leve usado nesse controle falha no teste atômico abaixo.

## De uma população de modos à dispersão

Nos demais testes conservamos a referência geométrica histórica $a_0=137{,}036082448\ldots$ para reproduzir os cálculos originais. Em unidades naturais, com massas em GeV, subtraímos a polarização em zero:

$$
P(Q)=\int \rho(s)\frac{Q^2}{s(s+Q^2)}\,ds,\qquad
\rho_m(s)=\frac{v(3-v^2)}{6\pi},\quad v=\sqrt{1-4m^2/s},\quad s\ge4m^2.
$$

O núcleo de par é uma entrada da redução efetiva. O espectro leptônico soma elétron, múon e tau. No teste inicial, um projetor $I-uu^\dagger$ retém dois modos relativos de um tripé. Aplicado à corrente normalizada $I/\sqrt3$, produz peso inclusivo $2/3$, repartido entre retorno coerente $4/9$ e flutuações $2/9$. Só nesta última parcela trocamos s no núcleo por $(\sqrt s+\Delta)^2$, conservando a medida. Usar o custo eletrônico produz 127,99851 a 91,1876 GeV; a proximidade ao inteiro 128 não constitui validação.

A alternativa hadrônica usa cinco ressonâncias vetoriais e um contínuo, substituindo o primeiro polo por uma banda de dois píons. A variante “pico e carga” mantém o valor do fator de forma na origem e calibra a altura da ressonância. Usamos transmissão e início do contínuo unitários nas tabelas seguintes. As massas e larguras são entradas externas ([tabela II](https://arxiv.org/abs/0907.5310)); a banda usa largura de 0,1474 GeV. Não se extraiu esse espectro da Hessiana da ação.

## O que a fonte modifica?

O átomo sonda fortemente o momento $\int\rho(s)ds/s^2$. Um limiar leve espúrio produz um efeito grande mesmo quando a alta energia parece correta. Estados coulombianos normalizados, regulares na origem, potencial nulo no infinito e primeira ordem em perturbação. A tabela usa 1S para H e 2P menos 2S para o hidrogênio muônico.

| Parcela hadrônica | H 1S (kHz) | Hidrogênio muônico (meV) |
|---|---:|---:|
| Limiares leves, transmissão 2/3 sem custo | −238617,41 | 227,80405 |
| Dois píons e demais canais | −3,46667 | 0,011479 |
| Referência teórica | −3,40 ± 0,07 | 0,0113 ± 0,0003 |

Referências: [hidrogênio](https://arxiv.org/abs/nucl-th/9812053) e [hidrogênio muônico](https://arxiv.org/pdf/physics/9906002#page=10). São parcelas calculadas do deslocamento, não medições do espectro total. No muônio a banda dá −3,42244 kHz em 1S, mesmo sem próton. Subtrair o muônio com o peso da razão cúbica das massas reduzidas elimina quase toda essa parcela, mas preserva a correção de tamanho do próton.

Para uma casca de raio R, a parte elétrica de tamanho finito em 2P menos 2S é $-\alpha k^3R^2e^{-kR}/12$, com $k=\mu\alpha$. Segue da diferença de potencial $\alpha(1/r-1/R)$ dentro da casca e zero fora. A 0,84 fm, a casca dá −3,65651 meV no hidrogênio muônico e o dipolo de mesmo raio dá −3,65174 meV. Três contribuições equidistantes de mesmo peso dão a mesma amplitude média da casca; a intensidade média distingue os pares. Para um triângulo equilátero a variância começa em $(QR)^4/180$. Esta potência de momento não identifica a ordem de correlação da nota 06.

A comparação separa parcelas por construção. Não inclui uma solução conjunta para a reação dinâmica do próton, polarizabilidade, recuo além da massa reduzida ou troca de dois fótons.

[Comparações em aceleradores e reprodução](11_dispersao_comparacoes.md).
