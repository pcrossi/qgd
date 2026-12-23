# 13 — Sensibilidade das reduções à normalização elétrica

Quanto muda uma expressão se substituirmos apenas $a=\alpha_{\rm geom}$ por $b=\alpha_{(4)}$? Mantemos fixos massas, escalas, limiares e parâmetros do fundo. O [programa](scripts/sensibilidade.py) avalia razões adimensionais em partes por milhão com o inverso central arredondado da nota 09. É um controle algébrico de sensibilidade, não uma nova solução dos capítulos.

| Expressão | Variação relativa (ppm) |
|---|---:|
| Termo líder $\alpha/(2\pi)$ | +0,646262 |
| Escala coulombiana proporcional a $\alpha^2$ | +1,292525 |
| Parcela proporcional a $\alpha^4$ | +2,585051 |
| Grupo de Newton na fórmula reduzida do capítulo 20 | +46,871410 |

Para as potências, a razão é $(b/a)^p$. Na [redução gravitacional](<../../20_gravity_cosmology/20.2 - O grupo adimensional de Newton.md>), o fator exponencial amplia a variação:

$$
\frac{\Pi_G(b)}{\Pi_G(a)}
=\left(\frac ba\right)^4\frac{1+b}{1+a}
\exp\left(\frac{1/a-1/b}{2}\right).
$$

Os valores históricos do [controle magnético](../scripts/gmenos2_termo_lider.py) e do capítulo 20 distinguem a entrada geométrica da metrológica. Nos controles que já usam constantes de laboratório, como o [espectro do hidrogênio](../../22_hydrogen_atom/scripts/comparacao_gdq_dirac_operacional.py), a referência inicial é outra. A tabela não corrige esses resultados nem implica que todo o espectro escale com uma única potência.
