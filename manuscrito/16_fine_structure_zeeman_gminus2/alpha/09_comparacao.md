# 09 — Comparação metrológica e alcance da construção

O coeficiente de (3) descreve a interação elétrica de longo alcance.
Adotamos como referência o inverso da constante de estrutura fina
na normalização de baixa energia. A comparação pressupõe que o
transporte até o laboratório preserva a unidade de corrente da
[nota 01](01_acao_e_canal.md).

## Dados de entrada e independência do cálculo

A [tabela do NIST, CODATA 2022](https://physics.nist.gov/cuu/Constants/Table/allascii.txt),
linha “inverse fine-structure constant”, fornece o valor recomendado
$A_{\rm ref}=137,035999177$ e incerteza padrão $u_{\rm ref}=0,000000021$.
Trata-se de um ajuste metrológico de referência, não de uma medição
individual. A edição e os valores ficam fixos no
[comparador](scripts/comparar.py).

O [programa de integração](scripts/reproduzir.py) calcula primeiro os
volumes e inversos sem importar o comparador. O comparador recebe a
saída, reconstrói os inversos a partir dos volumes e confere os
arredondamentos. A seleção do setor de pares de quarto grau foi
exploratória, como discutido na [nota 07](07_selecao.md). Separar
os programas previne uma dependência numérica do valor recomendado,
mas não transforma a seleção anterior em previsão cega.

## Resultados adimensionais

Para cada resposta positiva C, definimos

$$
A=\alpha^{-1}=\frac{8\pi^4}{9C},\qquad
d_{\rm ppb}=10^9\frac{A-A_{\rm ref}}{A_{\rm ref}},\qquad
u_{\rm num}(A)\simeq A\,\frac{\mathrm{EP}(C)}{C}.
\tag{31}
$$

Um desvio negativo indica acoplamento maior que o recomendado. A
última coluna usa partes por bilhão do inverso, não de $\alpha$.

| Construção | C | Inverso A | Desvio (ppb) |
|---|---:|---:|---:|
| Independente | 0,631816895705 | 137,042645243 | +48 498,7 |
| Geométrica | 0,631847154049 | 137,036082448 | +607,7 |
| Grau quatro dos pares, só parcela par | 0,631847453929 | 137,036017410 | +133,1 |
| Grau quatro dos pares, ambas as parcelas | 0,631847562387 | 137,035993887 | −38,6 |
| Pares até grau oito | 0,631860304316 | 137,033230455 | −20 204,3 |
| Todos os suportes até grau oito | 0,631860290818 | 137,033233383 | −20 183,0 |

[Saída do comparador](resultados/comparacao.md). Os dígitos extras
facilitam conferir as operações. Para o quarto grau com ambas as
paridades, o EP propagado é $9,43\times10^{-7}$ no inverso. A diferença
de $-5,29\times10^{-6}$ equivale a −5,61 vezes
$\sqrt{u_{\rm num}^2+u_{\rm ref}^2}$, tratando os erros como
independentes. A proximidade não implica concordância dentro desses
erros. A razão é diagnóstica: não inclui erro de redução física,
incerteza na escolha do setor, truncamento das alternativas ou uma
cota global de quadratura. Não é um teste estatístico da teoria completa.

## O que o leitor pode verificar

A contagem da rede, a uniformização da referência, a projeção angular
e os coeficientes de pares têm derivações explícitas sob as hipóteses
indicadas. As integrais têm programas independentes do dado metrológico.
O [limite geométrico calculado](08_aproximacao_geometrica.md) descreve
a proximidade entre duas expressões na mesma régua.

A principal distinção física é entre medir uma correlação orientada
de quatro amplitudes e ler a resposta das intensidades normalizadas.
Manter os demais graus altera o resultado muito mais que o EP. Uma
derivação preditiva precisa mostrar por que o canal elétrico seleciona
(26), incluindo sua referência independente, em vez de (24). O dado
metrológico não decide qual operação a ação implementa.
