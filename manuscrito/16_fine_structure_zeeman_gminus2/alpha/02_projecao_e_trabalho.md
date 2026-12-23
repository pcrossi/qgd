# 02 — Projeção coerente e trabalho das quatro fibras

Na [nota 01](01_acao_e_canal.md), o laboratório lê um único coeficiente.
Como um conjunto de deformações internas pode produzi-lo? Considere
quatro amplitudes adimensionais $\xi$ e esforços conjugados F, medidos
na mesma unidade de trabalho. Por exemplo, se a elongação for
$\delta\ell/\ell$, seu conjugado é a força longitudinal multiplicada
por $\ell$. O produto $F^T\delta\xi$ mede o trabalho virtual nessa régua.

## Uma leitura escalar

Em bases duais ortonormais fixadas antes da média, suponha a resposta
linear $\xi=\mathsf C_E F$. Se a população de respostas for invariante
sob mudanças de sinal e permutações suficientes para anular termos
mistos e igualar as diagonais, sua resposta média é $C_E I_4$.
É suficiente, por exemplo, a isotropia sob $SO(4)$: rotações de meia
volta em planos coordenados anulam cada elemento fora da diagonal,
e rotações de quarto de volta igualam os elementos diagonais.
Esta hipótese se refere às quatro portas físicas. A simetria dos
cinco ângulos sozinha não prova essa representação. A média da inversa
da rigidez também pode diferir da inversa da rigidez média.

A leitura usa o mesmo eixo unitário n na fonte e na detecção. Para uma
orientação $u\in S^3$ atribuímos a cada uma das três direções torsionais
a mesma amplitude $(n\cdot u)^2/\pi^2$, na convenção projetiva do
manuscrito, capítulo 16, §16.1 e nota técnica sobre a média de Einstein.
A soma é coerente: os sinais e as fases relativos são iguais. Adotamos
essa normalização da sonda como dado da redução. O perfil da fonte é

$$
F(u)=j(u)n,\qquad j(u)=\frac{3}{\pi^2}(n\cdot u)^2.
\tag{4}
$$

Por isotropia podemos tomar $n=e_1$. Denote por A e B as médias de
$u_1^4$ e $u_1^2u_2^2$ na área normalizada da esfera. A rotação que
leva $e_1$ a $(e_1+e_2)/\sqrt2$ dá $4A=2A+6B$, pois as potências
ímpares desaparecem. O quadrado de $\sum_i u_i^2=1$ dá $4A+12B=1$.
Assim $A=1/8$ e $B=1/24$. O volume $2\pi^2$ da esfera já está no
denominador da média.

$$
\mathcal P_{\rm iso}=\langle j^2\rangle=\frac9{8\pi^4},\qquad
\langle F^T\xi\rangle=\mathcal P_{\rm iso} C_E .
\tag{5}
$$

A última igualdade vale para resposta escalar comum ou média
condicional escalar constante dado u. Uma correlação entre a orientação
e a complacência exigiria manter ambas dentro da integral. Três
contribuições de fases independentes uniformes dariam 3 em lugar de 9
no numerador. A coerência tem, portanto, consequência quantitativa.

O pareamento final é duas vezes o trabalho acumulado ao ligar uma
fonte linear desde zero: $\int_0^1 (sF)^T\mathsf C_E F\,ds=F^T\xi/2$.
A identificação de (5) com o coeficiente de (3) requer que a redução
preserve a normalização do pareamento bilinear. É justamente essa
identificação que se testa ao escrever $\alpha_E=\mathcal P_{\rm iso}C_E$.

## Qual volume?

Para uma célula de esforços de volume finito positivo, a transformação
linear multiplica o volume por $|\det\mathsf C_E|$. Quando a resposta
é escalar positiva,

$$
\frac{\operatorname{Vol}_\xi(\mathsf C_E\,\mathcal B)}
{\operatorname{Vol}_F(\mathcal B)}=C_E^4.
\tag{6}
$$

Mudar unidades exige transportar também os dois elementos de volume.
O resultado é uma razão de volumes, distinta do volume isolado de
um elipsoide de trabalho fixo, que escala com a raiz do determinante.
Se a resposta fosse anisotrópica, a média sobre eixos de
$n^T\mathsf C_E n$ daria o traço dividido por quatro. A média geométrica
só coincide com ela para autovalores positivos iguais.

Resta identificar que medida angular representa a razão (6). A
[nota 03](03_camara_e_medida.md) constrói a medida antes de fazer
qualquer identificação mecânica.
