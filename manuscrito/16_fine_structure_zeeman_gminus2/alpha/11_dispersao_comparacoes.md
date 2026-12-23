# 11 — Uma resposta, diferentes sondas

Mantemos a banda de dois píons da [nota 10](10_variacao_e_separabilidade.md), sem reajustar os parâmetros entre intervalos. Distinguimos diferenças medidas, avaliações teóricas e extrações do acoplamento a partir de seções de choque.

## Transferência espacial

Em $Q^2=-t>0$ comparamos os extremos de cada intervalo em GeV². A primeira linha é $10^5[P(Q_2)-P(Q_1)]/a_0$; as duas seguintes são $P(Q_2)-P(Q_1)$ na régua do inverso de $\alpha$.

| Experimento | Intervalo | Extração | Modelo |
|---|---|---:|---:|
| [OPAL](https://arxiv.org/abs/hep-ex/0505072) | 1,81–6,07 | 440 ± 78 | 459,98 |
| [L3](https://arxiv.org/abs/hep-ex/0002035) | 2,10–6,25 | 0,78 ± 0,26 | 0,572 |
| L3 | 12,25–3434 | 3,80 ± 1,29 | 3,799 |

O controle mais restritivo isola a contribuição hadrônica $\Delta\alpha_{\rm had}=P_{\rm had}/a_0$. A [avaliação de Jegerlehner](https://arxiv.org/pdf/1711.06089#page=4) combina dados e QCD.

| Q (GeV) | Avaliação dispersiva | Banda de dois píons e demais canais hadrônicos |
|---|---:|---:|
| 2 | 0,006409 ± 0,000063 | 0,006636 |
| 91,1876 | 0,027483 ± 0,000118 | 0,027016 |

Há excesso na primeira escala e déficit na segunda. Um multiplicador único teria de pertencer simultaneamente a [0,95635; 0,97534] e [1,01291; 1,02164]. Acrescentar só peso positivo também falha pela positividade do núcleo espacial. Com os mesmos léptons de um laço, a segunda linha dá 129,02784 para o inverso total no modelo e 128,96388 ao substituir apenas a parcela hadrônica. Este último é um controle híbrido.

## Transferência temporal

Para $S=E^2$ acima das ressonâncias incluídas, continuamos $Q^2\to-S-i0$. Usamos a parte real da polarização subtraída, com valor principal do núcleo $S/[s(S-s)]$. Cada contínuo de peso constante c iniciado em b contribui com $c\ln|1-S/b|$. Conferimos os léptons pela integral de Feynman e pela representação espectral com subtração analítica do polo. A comparação usa as extrações publicadas, sem repetir o ajuste eletrofraco.

| E (GeV) | Inverso extraído | Modelo |
|---|---:|---:|
| [TOPAZ](https://doi.org/10.1103/PhysRevLett.78.424) 57,77 | 128,5 ± 1,8 ± 0,7 | 129,676 |
| [OPAL](https://arxiv.org/pdf/hep-ex/0309053#page=53) 188,6 | 127,1 (+3,8/−3,3) | 128,001 |
| 191,6 | 134,9 (+16,5/−10,7) | 127,978 |
| 195,5 | 131,2 (+6,9/−5,7) | 127,950 |
| 199,5 | 130,3 (+7,2/−5,8) | 127,921 |
| 201,6 | 134,1 (+11,5/−8,5) | 127,906 |
| 204,9 | 122,1 (+5,5/−4,4) | 127,883 |
| 206,6 | 123,4 (+4,0/−3,4) | 127,872 |

O combinado OPAL a 193,2 GeV, 127,4 (+2,1/−2,0), reutiliza as sete linhas e dados anteriores. A redução fornece 127,966; alterar a transmissão para 2/3 dá 129,169. Os erros experimentais admitem ambas as variantes. Não há ajuste global nem estimativa completa da incerteza de modelo. A região temporal das próprias ressonâncias exige tratamento das larguras e da parte imaginária.

## Reprodução e alcance

Na pasta desta nota, com Python, NumPy e SciPy conforme [dependências](requirements.txt):

~~~sh
python3 -IB scripts/dispersao/reproduzir.py
~~~

O [executor](scripts/dispersao/reproduzir.py) imprime em Markdown os [13 controles registrados](resultados/dispersao.md). Cada título da saída leva ao respectivo código. As rotinas de hidrogênio eletrônico e muônio imprimem 2S menos 2P, enquanto as de hidrogênio muônico e casca usam 2P menos 2S. Na saída temporal, as últimas sete linhas dão energia, inverso calculado e diferença em unidades do erro experimental do lado correspondente.

Os testes incluem identidades, refinamento de quadratura e comparações fenomenológicas (classes 1–3 e 6). O custo do par é uma variação de sensibilidade; Robin utiliza o valor metrológico por construção (calibração inversa). O teste temporal refina a tolerância de 1e-8 a 1e-11 e exige diferença menor que 2e-7 no inverso; o espacial hadrônico compara 1e-8 e 1e-12. Isso controla a integração, não o erro físico.

O conjunto mostra como manter uma referência cosmológica fixa e variar a resposta com a resolução. A separação exata da dispersão e do estado do fundo continua condicionada ao espectro. A concordância nos intervalos do LEP não elimina a discrepância na avaliação hadrônica nem determina o espectro pela ação.
