# A constante de estrutura fina — cálculos do capítulo 16

A [seção 16.1](<../16.1 - A constante de estrutura fina herdada.md>) apresenta o argumento físico. As notas 01–09 usam uma numeração própria de equações. A normalização do canal e a escolha das correlações são hipóteses distintas.

## Da similitude ao canal elétrico

- [00 — Buckingham, Sommerfeld e a analogia com Reynolds](00_similitude_e_buckingham.md)
- [01 — Da ação ao canal elétrico](01_acao_e_canal.md)
- [02 — Projeção coerente e trabalho das quatro fibras](02_projecao_e_trabalho.md)
- [03 — A câmara, a fibra eliminada e os volumes relativos](03_camara_e_medida.md)

## Da onda comum à comparação metrológica

- [04 — Cinco leituras de uma mesma onda](04_cinco_leituras.md)
- [05 — O que se integra quando as cinco leituras são independentes?](05_volume_independente.md)
- [06 — Como duas portas alteram a integral](06_correlacoes.md)
- [07 — O determinante seleciona o quarto grau?](07_selecao.md)
- [08 — Quanto se perde ao substituir o trabalho pelo volume da câmara?](08_aproximacao_geometrica.md)
- [09 — Comparação metrológica e alcance da construção](09_comparacao.md)

## Variação com a escala e resposta do exterior

- [10 — A mesma geometria em diferentes escalas](10_variacao_e_separabilidade.md)
- [11 — Uma resposta, diferentes sondas](11_dispersao_comparacoes.md)
- [12 — Calibração inversa de Robin](12_reacao_exterior_robin.md)
- [13 — Consequências para as demais reduções](13_sensibilidade.md)

## Reprodução

Na pasta desta página, use Python 3 com as versões de [NumPy e SciPy](requirements.txt). Execute primeiro a integração e só depois o confronto metrológico:

```bash
python3 -IB scripts/verificar_geometria.py
python3 -IB scripts/verificar_pares.py
OPENBLAS_NUM_THREADS=1 python3 -IB scripts/reproduzir.py
python3 -IB scripts/comparar.py resultados/graus_pares.md
OPENBLAS_NUM_THREADS=1 python3 -IB scripts/controles.py
OPENBLAS_NUM_THREADS=1 python3 -IB scripts/dispersao/reproduzir.py
python3 -IB scripts/robin.py
```

O comparador lê a [execução arquivada](resultados/graus_pares.md). Para avaliar outra execução, substitua esse caminho pelo arquivo contendo a saída da integração. Confira a [comparação](resultados/comparacao.md), os [controles modais](resultados/controles.md) e a [dispersão](resultados/dispersao.md). Os controles começam com duas matrizes já reduzidas; não reconstroem a Hessiana original.

Na subpasta `lean/`, execute `lean FineStructurePairs.lean`. O [certificado](lean/FineStructurePairs.lean) verifica identidades algébricas, sem certificar a seleção física ou a precisão da integração.
