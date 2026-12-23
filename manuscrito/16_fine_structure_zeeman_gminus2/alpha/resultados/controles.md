# Controles da reação modal

[Texto](../index.md) · [Programa](../scripts/controles.py) · [Grade 4 × 10](../scripts/modal_4.json) · [Grade 5 × 12](../scripts/modal_5.json)

Execução em cópia isolada da pasta scripts, com NumPy e SciPy:

`OPENBLAS_NUM_THREADS=1 python3 -IB scripts/controles.py`

## O que entra no cálculo

Cada arquivo contém a grade, a frequência de referência, cinco mapas espaciais L de dimensão 4 × 12 antes da fase e a matriz de reação M. A redução modal retém quatro canais métricos e dois campos escalares de perfil. A matriz representa a soma de Schur $-\sum_j T_j^\top H_j^+T_j$ dos setores de graus 2 e 4, com corte relativo de pseudoinversa de $10^{-8}$. Aqui os operadores reduzidos são **dados de entrada**. A reprodução começa após essa eliminação e não verifica a derivação desde a ação.

Nos produtos dos 12 modos reais, os 144 pares ordenados reduzem-se por simetria aos 78 pares $0\le i\le j<12$ em ordem lexicográfica. Armazena-se o triângulo superior da matriz simétrica de ordem 78 por linhas (3081 números). O corte espectral absoluto de $10^{-10}$ no programa atua na reconstrução da reação, não na pseudoinversa anterior.

## Leitura dos controles

- D (avaliação direta e consistência): o mesmo pareamento por lado admite razões de volume diferentes.
- E (consistência): 800 pontos para identificar simetrias e 400 para conferir os geradores. As dimensões referem-se ao modelo modal.
- F (convergência): 2048 estados de Sobol, semente 58000, amplitude 0,1; compara-se o retorno em 10 e 20 passos. A conservação da norma não exige retorno individual.
- G (consistência e convergência): 12 réplicas por resolução; SE é o erro padrão entre réplicas para a inclinação, não uma incerteza experimental.

Estes testes não recalculam a constante de estrutura fina.

## Saída da execução isolada

```text
D: c, pairing per side, ratio 1/2 1 1/16
D: c, pairing per side, ratio 1 1 1
D: c, pairing per side, ratio 2 1 16
grid 4 nu 0.026920307089624538
E: orthogonal, canonical, center, residual 19 11 2 1.5890380442138037e-15
F: steps, median, aligned, norm error 10 0.027552303385457833 0.027359129783231476 2.0516921495072893e-13
F: steps, median, aligned, norm error 20 0.027552303385408483 0.027359129783193756 1.2656542480726785e-14
F: max discrepancy 3.275460936653966e-11
grid 5 nu 0.026920307089624156
E: orthogonal, canonical, center, residual 19 11 2 3.0950922705851036e-16
F: steps, median, aligned, norm error 10 0.027372050654408956 0.027096930827906304 1.7574830479816228e-13
F: steps, median, aligned, norm error 20 0.027372050654431844 0.027096930827908226 1.0880185641326534e-14
F: max discrepancy 2.5465768511212353e-11
G: power, slope, SE 13 -7.794078557090093e-05 2.8251851532086614e-06
G: power, slope, SE 16 -8.002125260022275e-05 6.394528709790074e-07
```
