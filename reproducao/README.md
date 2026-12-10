# Reprodução dos resultados

Scripts que regeneram, com o próprio QGIS, os resultados publicados no Release. Os parâmetros dos
algoritmos são os mesmos usados em aula (extraídos do histórico de processamento do QGIS).

| Script | O que gera | Requisitos |
|---|---|---|
| `pipeline_resultados.py` | Pilares 2 e 3: seleção de bares/restaurantes, KPIs, Gi*, Local Moran's I, custo por galpão (QNEAT3), IDW | QGIS 3.44, plugins **QNEAT3** e **Hotspot Analysis** (versão da aula, `HotSpotAnalysis_v4.0.0_aula.zip` no Release), e o banco com os pontos dos alvarás, gerados pela sua geocodificação da tabela pública (veja `docs/opcoes_de_geocodificacao.md`) |
| `johnsnow_resultados.py` | case John Snow: centros, elipses, distância padrão, heatmap, matriz de distância | QGIS 3.44+, plugin **LFTools** |

```
# Windows (ajuste QGIS_PREFIX se necessário)
set BANCO_COMPLETO=C:\caminho\para\bdPortoAlegre_geointeligencia.gpkg
python pipeline_resultados.py saida.gpkg corrigida idw.tif
"C:\Program Files\QGIS 3.44.11\bin\python-qgis-ltr.bat" johnsnow_resultados.py ..\banco_dados\CaseDrJohnSnow_Didatico.gpkg heatmap.tif
```

`corrigida` usa a seleção com parênteses (ver `NOTA_CORRECAO.md`); `aula` reproduz exatamente a consulta do vídeo.

> O plugin LFTools só inicia com interface gráfica; o script registra apenas o seu provedor de algoritmos.
> **`qgis_process` e o Hotspot Analysis da aula.** Pela interface do QGIS o plugin funciona como está. Para os
> scripts (linha de comando), a versão da aula precisa de dois ajustes na cópia instalada: a linha
> `hasProcessingProvider=yes` no `metadata.txt` e, em `hotspot_analysis.py`, um método
> `def initProcessing(self): QgsApplication.processingRegistry().addProvider(self.provider)` (as versões 4.1+ já
> trazem os dois). O plugin também precisa estar habilitado no perfil do QGIS usado (`QGIS_CFG`). Com esses ajustes,
> o `pipeline_resultados.py` reproduz **exatamente** os resultados publicados (testado em 10/12/2026 a partir de um
> clone limpo + Release, com uma geocodificação simulada). Com outras versões do plugin, os resultados podem ter
> pequenas variações.
