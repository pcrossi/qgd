## 12 — Reação cosmológica residual: elongação e torção

Quanto o exterior da célula precisaria resistir à deformação para explicar a diferença entre a leitura completa de quarto grau e a referência da [nota 09](09_comparacao.md)? Consideramos uma condição efetiva de Robin na interface: a reação exterior é linear no deslocamento das fibras e soma-se à conormal interna. Para a mesma solicitação, uma reação positiva reduz a deformação. Mantemos fixo o projetor angular e supomos que a leitura de quarto grau admita a interpretação de resposta por determinante discutida na [nota 02](02_projecao_e_trabalho.md).

Sejam $\xi$ as quatro deformações, $F$ o esforço aplicado e $\Pi_n=\mathsf K\xi$ a reação interna, com rigidez positiva $\mathsf K$. Medimos a rigidez exterior $\mathsf R_{\rm cos}$ em unidades da interna. Na base de uma elongação e três torções equivalentes, a hipótese é

$$
\Pi_n+\mathsf R_{\rm cos}\xi=F,\qquad
\mathsf D=\mathsf K^{-1/2}\mathsf R_{\rm cos}\mathsf K^{-1/2}
=R\,\mathrm{diag}\left(f,\frac{1-f}{3},\frac{1-f}{3},\frac{1-f}{3}\right).
\tag{1}
$$

Aqui $R=\mathrm{tr}\,\mathsf D\ge0$ é a reação relativa total e $0\le f\le1$ é a fração atribuída à elongação. Essa fração descreve a distribuição de rigidez; a divisão do trabalho depende também das deformações. Como a suscetibilidade geométrica passa de $\mathsf K^{-1}$ a $(\mathsf K+\mathsf R_{\rm cos})^{-1}$, a razão dos determinantes é $1/\det(I+\mathsf D)$. A raiz quarta dá

$$
\frac{\alpha_{\rm eff}}{\alpha_{(4)}}=
\left[(1+fR)\left(1+\frac{1-f}{3}R\right)^3\right]^{-1/4}.
\tag{2}
$$

Expandindo o logaritmo de (2) e voltando à razão, obtemos

$$
\frac{\alpha_{\rm eff}}{\alpha_{(4)}}=
1-\frac R4+
\left[\frac1{32}+\frac18\left(f^2+\frac{(1-f)^2}{3}\right)\right]R^2
+O(R^3).
\tag{3}
$$

Em primeira ordem, a leitura elétrica distingue apenas o traço da reação relativa. A distribuição entre elongação e torção entra na segunda ordem. Há ainda um resultado exato: os quatro fatores de $\det(I+\mathsf D)$ têm média aritmética $1+R/4$. Pela desigualdade entre as médias aritmética e geométrica, seu produto é máximo, a $R>0$ fixo, somente para $f=1/4$. Como o produto cresce estritamente com $R$, essa divisão requer a menor reação total para produzir uma correção dada.

Na calibração inversa, tomamos $a=\alpha_{(4)}^{-1}=137{,}035993887$ e $b=\alpha_{\rm ref}^{-1}=137{,}035999177$. Igualar o produto em (2) a $(b/a)^4$ dá o intervalo exato

$$
4(b/a-1)\le R\le (b/a)^4-1.
\tag{4}
$$

O limite inferior corresponde à divisão igual pelas quatro fibras. O superior decorre de $\det(I+\mathsf D)\ge1+R$ e é atingido com elongação pura. A tabela apresenta as rigidezes relativas em partes por bilhão. As casas adicionais na última coluna servem para comparar as soluções da mesma equação com os valores centrais fixos.

| Fração de elongação | Elongação | Cada torção | Total |
|---:|---:|---:|---:|
| 0% | 0,000 | 51,471 | 154,411987 |
| 10% | 15,441 | 46,324 | 154,411987 |
| 25% | 38,603 | 38,603 | 154,411986 |
| 50% | 77,206 | 25,735 | 154,411987 |
| 75% | 115,809 | 12,868 | 154,411990 |
| 90% | 138,971 | 5,147 | 154,411993 |
| 100% | 154,412 | 0,000 | 154,411995 |

O [cálculo por bisseção](scripts/robin.py) reproduz a tabela com 36 e 60 dígitos de precisão. A variação total entre os extremos é inferior a $10^{-5}$ ppb, enquanto a propagação linear das incertezas de integração e de referência da [nota 09](09_comparacao.md) dá cerca de $27{,}5$ ppb em $R$. Assim, a calibração estima a escala da reação necessária, mas deixa a fração $f$ indeterminada. O mínimo em (4) é uma propriedade da razão de determinantes. Para estabelecer uma preferência física pela divisão isotrópica seria preciso obter a reação exterior independentemente da referência experimental.
