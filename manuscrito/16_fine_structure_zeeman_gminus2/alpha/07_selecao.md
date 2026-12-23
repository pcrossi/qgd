# 07 — O determinante seleciona o quarto grau?

Na [nota 04](04_cinco_leituras.md) o determinante de uma covariância
cruzada forneceu exatamente a potência quatro. Na [nota 06](06_correlacoes.md)
a mesma potência apareceu como um dos termos da expansão. Podemos
identificar essas duas operações?

## Um caso em que a seleção é exata

Sejam A e B matrizes reais de ordem quatro. Cada par de colunas
$(A_j,B_j)$ é centrado e tem o mesmo momento cruzado M. Suponha
independência entre os quatro pares e segundos momentos finitos.
A expansão por permutações dá

$$
E[\det A\det B]=
\sum_{\sigma,\tau}\operatorname{sgn}(\sigma)\operatorname{sgn}(\tau)
\prod_{j=1}^4 M_{\sigma(j),\tau(j)}=4!\det M .
\tag{27}
$$

Para cada permutação fixa da primeira matriz, reindexar as colunas
deixa a expansão de um determinante. Assim uma leitura de volumes
orientados com quatro realizações independentes selecionaria exatamente
$K_d^4$ quando M é o bloco de (15).

Na leitura de intensidades, as quatro componentes são medidas em uma
realização compartilhada. Os produtos em (17) usam escalas positivas,
e (22) resulta de dividir pela soma das intensidades. Essas operações
não satisfazem automaticamente a hipótese das quatro colunas de (27).
Há ainda uma distinção mecânica: conhecer a covariância cruzada não
fornece a derivada da deformação em relação ao esforço de (6).

## Teste discriminante

Fixar o circuito e o trabalho. Trocar apenas os termos retidos na
densidade. [Saída reproduzida](resultados/reproducao.md), com 12
réplicas de $2^{16}$ pontos e EP entre réplicas propagado até C:

| Leitura | C | EP de C | Inverso pelo projetor |
|---|---:|---:|---:|
| Independente, determinística | 0,631816895705 | — | 137,042645243 |
| Grau quatro dos pares, só parcela par | 0,631847453929 | 3,29 × 10⁻⁹ | 137,036017410 |
| Grau quatro dos pares, ambas as parcelas | 0,631847562387 | 4,35 × 10⁻⁹ | 137,035993887 |
| Pares até grau oito | 0,631860304316 | 2,10 × 10⁻⁷ | 137,033230455 |
| Todos os suportes até grau oito | 0,631860290818 | 2,11 × 10⁻⁷ | 137,033233383 |

O termo ímpar altera C em cerca de $1,08\times10^{-7}$. Reincluir
os demais graus dos pares altera C em cerca de $1,27\times10^{-5}$.
A seleção em (26) tem consequência mensurável no cálculo. A soma
até grau oito não tem aqui uma cota certificada de todo o restante.

Na referência determinística as duas últimas grades diferem em cerca
de $2\times10^{-14}$ no volume. A cota de série de (20) é inferior
a $2,64\times10^{-13}$. A quadratura independente pelo resto angular
dá $C=0,63181919\pm0,00000167$. O EP não inclui o erro comum da
referência, nem certifica o modelo físico.

## Alcance

Os cálculos são avaliações diretas, testes de convergência e de
consistência. Os coeficientes de (26) não foram calibrados pelo valor
experimental. O destaque ao quarto grau ocorreu após a inspeção das
alternativas e com a expressão geométrica conhecida. Assim a escolha
é exploratória, não uma previsão cega.

A afirmação condicional é precisa: se a redução elétrica retém a
referência e apenas o termo de pares selecionado por (26), com as
normalizações de (3) e (5), a tabela fornece o acoplamento correspondente.
Para derivar essa seleção da ação seria necessário especificar a
operação sobre a resposta conjugada que reproduz (25) e elimina os
outros termos de (24) e os demais suportes. O lema (27) sozinho
não fornece tal operação.
