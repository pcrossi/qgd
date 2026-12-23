# Decomposição numérica dos pares

Classes 1–3. Rodar `OPENBLAS_NUM_THREADS=1 python3 -IB scripts/reproduzir.py` em `alpha/`. Os quatro coeficientes B1 a B4 correspondem aos graus 2, 4, 6 e 8, com os estimadores da soma de pares. A linha «Grau quatro dos pares» usa a média explícita sobre os dez pares. A rotina verifica o núcleo de grau dois e a soma por réplica. A verificação geométrica distingue as duas convenções de sinais da nota 03. A execução histórica permanece em [reprodução](reproducao.md).

```text
Órbita, estabilizador do relógio: 1920 192
Erro máximo da covariância: 4.440892098500626e-16 soma dos determinantes: 0.008544921875000002
Fator dos dez pares: 35/4096
Coeficiente por par na soma simetrizada: 7/8192
Polinômios condicionados: 17 pontos racionais verificados.
Cauda da série: 2.6335383453306963e-13
Gauss 48 2 V: 0.15928894341263 0.15935468433752 0.15935472337409 0.15935472339855
Gauss 80 3 V: 0.15928894351524 0.15935468482361 0.15935472364368 0.15935472366995
Gauss 112 3 V: 0.15928894351524 0.15935468482360 0.15935472364367 0.15935472366993
Independente: C=0.631816895705 inverso=137.042645243
Sobol 13
B1=4.651873106e-05 ΔV=1.09028275933e-05 EP(ΔV)=7.144e-07
B2=0.003632723182 ΔV=3.10413357834e-05 EP(ΔV)=7.757e-08
B3=0.002418126311 ΔV=8.30197784337e-07 EP(ΔV)=2.251e-09
B4=0.001472879345 ΔV=2.063075579e-08 EP(ΔV)=6.006e-11
Controle independente: ΔV=-7.50695663435e-06 C=0.631809454592 EP=9.3e-06 inverso=137.044259258
Paridade par: ΔV=3.08390167978e-05 C=0.631847461473 EP=1.59e-08 inverso=137.036015774
Grau quatro dos pares: ΔV=3.09383915285e-05 C=0.631847559960 EP=1.64e-08 inverso=137.035994414
Pares até 8: ΔV=4.27949919168e-05 C=0.631859310319 EP=7.32e-07 inverso=137.033446026
Todos até 6: ΔV=4.27792527654e-05 C=0.631859294721 EP=8.3e-07 inverso=137.033449409
Todos até 8: ΔV=4.27736491204e-05 C=0.631859289168 EP=8.3e-07 inverso=137.033450614
Grau quatro sem simetrizar o estimador: ΔV=3.10413357834e-05 C=0.631847661984 EP=7.69e-08 inverso=137.035972286
Sobol 16
B1=5.122832208e-05 ΔV=1.20066379875e-05 EP(ΔV)=2.136e-07
B2=0.003621142066 ΔV=3.09423760562e-05 EP(ΔV)=1.426e-08
B3=0.002412799127 ΔV=8.28368840904e-07 EP(ΔV)=4.254e-10
B4=0.001472351711 ΔV=2.06233651683e-08 EP(ΔV)=1.436e-11
Controle independente: ΔV=2.31443057368e-06 C=0.631819189782 EP=1.67e-06 inverso=137.042147654
Paridade par: ΔV=3.08314047719e-05 C=0.631847453929 EP=3.29e-09 inverso=137.036017410
Grau quatro dos pares: ΔV=3.09408402744e-05 C=0.631847562387 EP=4.35e-09 inverso=137.035993887
Pares até 8: ΔV=4.37980062498e-05 C=0.631860304316 EP=2.1e-07 inverso=137.033230455
Todos até 6: ΔV=4.37912429817e-05 C=0.631860297613 EP=2.11e-07 inverso=137.033231909
Todos até 8: ΔV=4.37843859184e-05 C=0.631860290818 EP=2.11e-07 inverso=137.033233383
Grau quatro sem simetrizar o estimador: ΔV=3.09423760562e-05 C=0.631847563909 EP=1.41e-08 inverso=137.035993557
```
