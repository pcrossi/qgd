# 04 — Cinco leituras de uma mesma onda

A uniformidade de uma leitura individual permite usar a carta da
[nota 03](03_camara_e_medida.md). Para que as cinco leituras sejam
independentes, seria preciso ainda que o estado comum não transmitisse
correlações entre elas. Construímos aqui um controle livre que permite
calcular essa transmissão sem dados experimentais.

## Do círculo de Hopf aos modos

Usamos o representante redondo de $S^3\subset\mathbb C^2$. Para
$j=0,\dots,4$, tome $a_j=2\pi j/5$ e
$z_j=(e^{ia_j},1)/\sqrt2$. No mapa de Hopf
$(2z_1\bar z_2,|z_1|^2-|z_2|^2)$, onde os índices agora designam as
duas componentes, os pontos projetam-se no equador. Escolhemos
o harmônico quadrático holomorfo com produto interno induzido:

$$
b(z)=(z_1^2,\sqrt2 z_1z_2,z_2^2),\qquad
b(z_i)b(z_j)^\dagger=(z_i z_j^\dagger)^2.
\tag{12}
$$

Os monômios são harmônicos no espaço real de quatro dimensões porque
o laplaciano complexo contém uma derivada anti-holomorfa. A normalização
segue da expansão do quadrado. Esta escolha de setor e o espaçamento
uniforme são hipóteses de redução; a geometria não obriga a excluir
outros harmônicos. Para nenhum passo precisamos identificar a rede
angular de cinco ciclos com os cinco pontos da esfera: atribuir uma
leitura a cada ciclo é parte da preparação.

Tomamos dois planos complexos de saída independentes. Para cada plano
sejam U e V vetores de três gaussianas complexas próprias independentes
com média zero e variância complexa um. As quadraturas da portadora
livre são compartilhadas:

$$
Y_j=b(z_j)(U\cos a_j+V\sin a_j).
\tag{13}
$$

Isso usa doze amplitudes complexas nos dois planos juntos. A esfera
uniforme obtida normalizando o vetor completo dá os mesmos contrastes,
pois a escala comum cancela. Com as saídas $Y_{j,1},Y_{j,2}$, definimos
$X_j=|Y_{j,1}|^2/(|Y_{j,1}|^2+|Y_{j,2}|^2)$. As intensidades são
exponenciais independentes de média um em cada ponto. A transformação
para soma s e fração X tem densidade $s e^{-s}$ em $s>0$, $0<X<1$.
Portanto cada X é uniforme. A ordenação decrescente de $|2X_j-1|$
fornece os cinco módulos $|x_i|/L$ de (10). Conservar os X originais
também é necessário para a leitura de fase.

## O que um par transmite

Para $\Delta=a_i-a_j$, o produto de (12) é
$e^{i\Delta}\cos^2(\Delta/2)$. As quadraturas de (13) acrescentam
$\cos\Delta$. A fase local sai das intensidades; substituindo
$Y_j$ por $e^{-ia_j}Y_j$ resulta

$$
K_{ij}=\cos\Delta\,\frac{1+\cos\Delta}{2},\qquad
K_1=\frac{1+\sqrt5}{16},\quad K_2=\frac{1-\sqrt5}{16}.
\tag{14}
$$

Aqui 1 e 2 indicam distância cíclica. De fato, para uma raiz quinta
primitiva $\zeta$, dividir a soma das cinco raízes por $\zeta^2$
mostra que $u=\zeta+\zeta^{-1}$ satisfaz $u^2+u-1=0$.
O sinal de $\cos(2\pi/5)$ distingue as raízes.

Em coordenadas reais de variância unitária, cada plano tem bloco
cruzado $K_{ij}I_2$ depois da rotação local. Antes dela, uma rotação de
determinante um multiplica o bloco. Os dois planos fornecem, juntos,

$$
\det M_{ij}=K_{ij}^4,\qquad
\sum_{i<j}\det M_{ij}=5(K_1^4+K_2^4)=\frac{35}{4096}.
\tag{15}
$$

A potência quatro resulta aqui do determinante de correlação entre
amplitudes. A razão (6) usa uma aplicação de esforço em deformação.
A coincidência do número de componentes motiva testar essa identificação,
mas cada matriz opera em espaços diferentes. Para examinar o que a
leitura efetiva seleciona, o passo seguinte é calcular seu volume com
e sem as correlações de (14).
