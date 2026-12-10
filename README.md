# Geointeligência Aplicada a Negócios

Material de apoio da disciplina **Geointeligência Aplicada a Negócios**, do MBA em Tecnologia para Negócios:
AI, Data Science e Big Data (PUCRS Online), com o **Prof. Dr. Abimael Cereda Junior** ([Geografia das Coisas](https://github.com/geografiadascoisas)).

O repositório reúne o **método** (projetos QGIS, modelos, estilos, consultas, expressões e scripts) e os
**dados abertos** usados em um estudo de caso completo sobre Porto Alegre/RS, organizado num *pipeline* de
geointeligência em quatro pilares:

| Pilar | Pergunta | Exercício |
|---|---|---|
| 1. Leitura do território | O que está acontecendo? | Alvarás de Porto Alegre 2015–2025, geocodificação, GeoPackage, EPSG:10665, filtro e animação temporal |
| 2. Análise do território | Por que está acontecendo? | Bares e restaurantes: ano médio, KPIs de crescimento pré/pós-Covid, Getis-Ord Gi*, Local Moran's I |
| 3. Articulação do território | Como operacionalizar? | OpenStreetMap (QuickOSM), matriz OD pela rede viária (QNEAT3), localização ótima de um centro de distribuição, IDW |
| 4. Orientação na decisão | Qual decisão gera mais valor? | PostGIS + GeoServer + MapStore: mapa web, dashboard e story map |

Antes dos pilares, há o case histórico do **Dr. John Snow** (cólera, Londres, 1854), com estatística espacial.

> 📍 **Os pontos dos alvarás não estão incluídos.** Para fazer os exercícios dos Pilares 1 a 3, geocodifique a
> tabela pública de alvarás com a ferramenta que preferir ([opções](docs/opcoes_de_geocodificacao.md)). Veja
> [por que os alvarás não estão georreferenciados aqui](#por-que-os-alvarás-não-estão-georreferenciados-aqui).

## Como usar

1. Instale o **QGIS 3.44 LTR** (https://qgis.org), a versão usada em aula, e os plugins:
   - **QuickOSM**, **QNEAT3** e **LFTools**, pelo repositório oficial (*Complementos → Gerenciar e instalar*);
   - **Hotspot Analysis**, na **versão usada em aula**: baixe `HotSpotAnalysis_v4.0.0_aula.zip` da página
     [**Releases**](../../releases) e use *Complementos → Gerenciar e instalar → Instalar a partir do ZIP*. O plugin
     depende dos pacotes Python `libpysal` e `esda`; se o QGIS não os instalar sozinho, abra o *OSGeo4W Shell*
     (instalado com o QGIS) e rode `pip install libpysal esda`. Para manter os resultados iguais aos da aula, não
     atualize esse plugin pelo gerenciador.

   > ⚠️ **Outras versões.** Com outra versão do QGIS ou do Hotspot Analysis (por exemplo, a 4.1, disponível no
   > repositório oficial como *Hotspot Analysis v3*), podem ocorrer **pequenas variações** em relação à aula, como
   > nos z-scores do Gi\*, nos valores do Local Moran's I e nos nomes dos campos de saída. Código-fonte e
   > histórico do plugin: https://github.com/geografiadascoisas/HotSpotAnalysis_Plugin
2. Clone ou baixe este repositório.
3. Baixe os arquivos da página [**Releases**](../../releases) e descompacte-os **na raiz do repositório**.
   Cada arquivo já vai para a pasta certa:
   - `banco_dados_publico.zip` → `banco_dados/`: bairros, OSM, pontos de aptidão dos galpões e resultados
     (KPIs, Gi*, Moran, custo de deslocamento e superfície IDW);
   - `john_snow_1854.zip` → `banco_dados/`: case John Snow;
   - `fonte_dados_abertos.zip` → `fonte_dados/` (shapefile oficial dos bairros) e `pyDownloader_GdC/`
     (CSV bruto dos alvarás).

   (`HotSpotAnalysis_v4.0.0_aula.zip` é o plugin do passo 1: não descompacte, instale pelo QGIS.)

   Confira a integridade com `SHA256SUMS.txt`.
4. Abra os projetos em `projetos/`: `JohnSnow.qgz`, `Pilar01.qgz`, `Pilar02_Inicio.qgz` (ponto de partida do
   Pilar 2), `Pilar02.qgz`, `Pilar03.qgz` e `Pilar04.qgz`.

Os projetos usam caminhos relativos (`../banco_dados/...`), então **não altere a estrutura de pastas**. Com o
banco público, as camadas de pontos dos alvarás aparecem como indisponíveis até você gravar a sua própria
geocodificação no banco ([passo a passo](docs/opcoes_de_geocodificacao.md#depois-de-geocodificar)).

## Estrutura

```
projetos/            projetos QGIS de cada etapa
symbology/           estilos (.qml / .sld)
models/              modelos do Model Designer (estatística espacial, matriz de distância, bares e restaurantes P1/P2)
querys/              consultas salvas (.qqf)
expressoes/          expressões da aula (.txt para copiar, .json para importar no QGIS)
pyDownloader_GdC/    download dos alvarás pela API de dados abertos + análise exploratória
plugins/             Temporal HUD (rótulo de ano/semestre em animações; requer QGIS 4)
reproducao/          scripts que regeneram os resultados com qgis_process
webgis/              docker-compose do Pilar 4 (PostGIS + GeoServer + MapStore, mesmas versões da aula) + passo a passo
metadados/           metadados ISO 19115 (YAML de origem + XML ISO 19139)
docs/                dicionário de dados e opções de geocodificação
banco_dados/  fonte_dados/   preenchidas pelos arquivos do Release
```

## Por que os alvarás não estão georreferenciados aqui?

A Prefeitura de Porto Alegre publica os alvarás como uma **tabela**, não como dado geográfico: cada registro
tem só o **logradouro e o bairro**, sem número do imóvel e sem coordenadas. Para colocar os 63.370 alvarás no
mapa é preciso **geocodificar**, isto é, converter cada endereço em um ponto usando um serviço de geocodificação.

Na disciplina, essa conversão foi feita com o **Google Maps Platform**. Os termos de uso do Google não permitem
armazenar e redistribuir livremente as coordenadas obtidas pelo serviço. Por isso, este repositório publica:

- a **tabela original** dos alvarás, como baixada da Prefeitura (`fonte_dados_abertos.zip`);
- os **resultados agregados**, por bairro (ano médio, KPIs, Gi*, Moran) e por galpão (custo de deslocamento),
  que não permitem reconstruir os pontos;
- um guia para você mesmo geocodificar a tabela, comparando opções abertas e comerciais
  ([`docs/opcoes_de_geocodificacao.md`](docs/opcoes_de_geocodificacao.md)).

Geocodificar a tabela faz parte do exercício do Pilar 1: escolher o serviço exige comparar precisão, custo,
limites e licença. Como não há número, o ponto cai no logradouro, e não no imóvel. Isso é suficiente para
análises agregadas por bairro, mas é uma limitação que deve ficar registrada nos metadados.

## Correção em relação às aulas gravadas

A seleção de bares e restaurantes foi corrigida: faltavam parênteses na expressão. Por isso, os números deste
material (1.542 alvarás) diferem levemente dos do vídeo (1.558). As conclusões não mudam. Veja
[`NOTA_CORRECAO.md`](NOTA_CORRECAO.md).

## Dados, metadados e licenças

- **Metadados** ISO 19115 (XML ISO 19139) de cada conjunto de dados estão em [`metadados/`](metadados/). Os
  mesmos metadados estão gravados dentro dos GeoPackages e aparecem em *Propriedades → Metadados* no QGIS.
- **Dicionário de dados**: [`docs/dicionario_de_dados.md`](docs/dicionario_de_dados.md).
- **Fontes e licenças de cada dado**: [`DATA_LICENSES.md`](DATA_LICENSES.md). Em resumo: dados abertos da
  Prefeitura de Porto Alegre; OpenStreetMap (ODbL); case John Snow a partir da digitalização de Robin Wilson.
- **Código** (scripts, plugin, modelos, estilos): licença MIT ([`LICENSE`](LICENSE)).
- **Textos e resultados** produzidos para a disciplina: CC BY 4.0.

## Leituras de apoio

- Câmara, G.; Monteiro, A. M.; Fucks, S. D.; Carvalho, M. S. *Análise Espacial e Geoprocessamento* (cap. 1 de
  *Análise Espacial de Dados Geográficos*, INPE): http://www.dpi.inpe.br/gilberto/livro/analise/
- Lopes, S. B. *Efeitos da dependência espacial em modelos de previsão de demanda por transporte*. Dissertação
  (Mestrado), EESC-USP. Disponível na Biblioteca Digital de Teses e Dissertações da USP: https://www.teses.usp.br
- Wilson, R. *John Snow's famous cholera analysis data in modern GIS formats*:
  https://blog.rtwilson.com/john-snows-famous-cholera-analysis-data-in-modern-gis-formats/

## Como citar

> Cereda Junior, A. (2026). *Geointeligência Aplicada a Negócios: material de apoio* (v1.0). Geografia das Coisas /
> PUCRS Online. https://github.com/geografiadascoisas/geointeligencia-aplicada-negocios
