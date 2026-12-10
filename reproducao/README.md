# Reprodução dos resultados

Scripts que regeneram, com o próprio QGIS, os resultados publicados no Release. Os parâmetros dos
algoritmos são os mesmos usados em aula (extraídos do histórico de processamento do QGIS).

| Script | O que gera | Requisitos |
|---|---|---|
| `pipeline_resultados.py` | Pilares 2 e 3: seleção de bares/restaurantes, KPIs, Gi*, Local Moran's I, custo por galpão (QNEAT3), IDW | QGIS 3.44+, plugins **QNEAT3** e **Hotspot Analysis**, e o **banco completo** com os pontos dos alvarás (🔒 plataforma PUCRS Online, ou gere o seu geocodificando a tabela pública; veja `docs/opcoes_de_geocodificacao.md`) |
| `johnsnow_resultados.py` | case John Snow: centros, elipses, distância padrão, heatmap, matriz de distância | QGIS 3.44+, plugin **LFTools** |

```
# Windows (ajuste QGIS_PREFIX se necessário)
set BANCO_COMPLETO=C:\caminho\para\bdPortoAlegre_geointeligencia.gpkg
python pipeline_resultados.py saida.gpkg corrigida idw.tif
"C:\Program Files\QGIS 3.44.11\bin\python-qgis-ltr.bat" johnsnow_resultados.py ..\banco_dados\CaseDrJohnSnow_Didatico.gpkg heatmap.tif
```

`corrigida` usa a seleção com parênteses (ver `NOTA_CORRECAO.md`); `aula` reproduz exatamente a consulta do vídeo.

> O plugin LFTools só inicia com interface gráfica; o script registra apenas o seu provedor de algoritmos.
> O Hotspot Analysis (v4) precisa declarar `hasProcessingProvider=yes` para rodar via `qgis_process`.
