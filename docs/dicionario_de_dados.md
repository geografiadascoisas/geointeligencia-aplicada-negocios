# Dicionário de dados

Gerado a partir dos esquemas dos GeoPackages. Campos dos alvarás não listados aqui seguem o dicionário oficial do conjunto *Cadastro de Alvarás* em https://dadosabertos.poa.br.

📍 = camada de pontos dos alvarás usada em aula; não distribuída (gere a sua geocodificando a tabela pública).


## `alvaras_PortoAlegre_2015_2025`

📍 Alvarás geocodificados (pontos). EPSG:10665 — não distribuída. Arquivo: `bdPortoAlegre_geointeligencia.gpkg` · 63.370 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `geom` | POINT | geometria |
| `ALVARA` | MEDIUMINT | número do alvará |
| `DATA_DEFERIMENTO` | DATETIME | data de deferimento do alvará |
| `EQUIPAMENTO` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `HORARIO` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `MOTIVO` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `DATA_EMISSAO_ALVARA` | DATETIME | data de emissão do alvará (base do recorte 2015–2025 e do ANO_ALVARA) |
| `ATIVIDADE` | TEXT | descrição da atividade licenciada (ex.: 'FUNERARIA', 'BARES ...', 'RESTAURANTE ...') |
| `AREA` | REAL | área informada no alvará |
| `ALVARA_ANTERIOR` | REAL | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `ANO_PROCESSO` | REAL | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `MES_VENCIMENTO` | REAL | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `DATA_EMISSAO_SEG_VIA` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `DATA_BAIXA` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `PROCESSO_SEI` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `BAIRRO` | TEXT | bairro informado no cadastro (texto; não é o resultado da junção espacial) |
| `NUMERO_PROCESSO` | REAL | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `LOGRADOURO` | TEXT | nome do logradouro (o cadastro não traz o número do estabelecimento) |
| `DATA_EXTRACAO` | DATETIME | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `PONTO_REFERENCIA` | MEDIUMINT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `DATA_INICIO_ATIVIDADE` | DATETIME | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `CODIGO_LOGRADOURO` | MEDIUMINT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `PREDIO` | MEDIUMINT | número do imóvel (atenção: não é o nome do prédio) |
| `BAIXADO` | MEDIUMINT | alvará baixado: 1 = sim, 0 = não |
| `DATA_VENCIMENTO` | DATETIME | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `_FULL_TEXT` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `PROCESSO_BAIXA_SEI` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `CODIGO_ATIVIDADE` | INTEGER | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `MEI` | MEDIUMINT | microempreendedor individual: 1 = sim, 0 = não |
| `NUMERO_BOLETIM` | REAL | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `_ID` | MEDIUMINT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `CIDADE` | TEXT | município (incluído para a geocodificação) |
| `ESTADO` | TEXT | UF (incluído para a geocodificação) |
| `PAIS` | TEXT | país (incluído para a geocodificação) |

## `alvaras_BaresRestaurantes_PortoAlegre_2015_2025`

📍 Bares e restaurantes não MEI (1.542 pontos) — não distribuída. Arquivo: `bdPortoAlegre_geointeligencia.gpkg` · 1.542 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `geom` | POINT | geometria |
| `ALVARA` | MEDIUMINT | número do alvará |
| `DATA_DEFERIMENTO` | DATETIME | data de deferimento do alvará |
| `EQUIPAMENTO` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `HORARIO` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `MOTIVO` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `DATA_EMISSAO_ALVARA` | DATETIME | data de emissão do alvará (base do recorte 2015–2025 e do ANO_ALVARA) |
| `ATIVIDADE` | TEXT | descrição da atividade licenciada (ex.: 'FUNERARIA', 'BARES ...', 'RESTAURANTE ...') |
| `AREA` | REAL | área informada no alvará |
| `ALVARA_ANTERIOR` | REAL | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `ANO_PROCESSO` | REAL | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `MES_VENCIMENTO` | REAL | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `DATA_EMISSAO_SEG_VIA` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `DATA_BAIXA` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `PROCESSO_SEI` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `BAIRRO` | TEXT | bairro informado no cadastro (texto; não é o resultado da junção espacial) |
| `NUMERO_PROCESSO` | REAL | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `LOGRADOURO` | TEXT | nome do logradouro (o cadastro não traz o número do estabelecimento) |
| `DATA_EXTRACAO` | DATETIME | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `PONTO_REFERENCIA` | MEDIUMINT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `DATA_INICIO_ATIVIDADE` | DATETIME | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `CODIGO_LOGRADOURO` | MEDIUMINT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `PREDIO` | MEDIUMINT | número do imóvel (atenção: não é o nome do prédio) |
| `BAIXADO` | MEDIUMINT | alvará baixado: 1 = sim, 0 = não |
| `DATA_VENCIMENTO` | DATETIME | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `_FULL_TEXT` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `PROCESSO_BAIXA_SEI` | TEXT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `CODIGO_ATIVIDADE` | INTEGER | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `MEI` | MEDIUMINT | microempreendedor individual: 1 = sim, 0 = não |
| `NUMERO_BOLETIM` | REAL | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `_ID` | MEDIUMINT | conforme o dicionário de dados oficial do conjunto em dadosabertos.poa.br |
| `CIDADE` | TEXT | município (incluído para a geocodificação) |
| `ESTADO` | TEXT | UF (incluído para a geocodificação) |
| `PAIS` | TEXT | país (incluído para a geocodificação) |
| `ANO_ALVARA` | MEDIUMINT | ano de emissão: to_int(left("DATA_EMISSAO_ALVARA", 4)) |

## `bairros_PortoAlegre_2016`

Bairros oficiais (LC 12.112/2016). EPSG:10665. Arquivo: `bdPortoAlegre_geointeligencia.gpkg` · 128 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `geom` | MULTIPOLYGON | geometria |
| `OBJECTID` | INTEGER | identificador no arquivo original da Prefeitura |
| `CODIGO` | INTEGER | código do bairro |
| `NOME` | TEXT(20) | nome do bairro oficial |
| `EDITOR` | TEXT(30) | responsável pela última edição (arquivo original) |
| `DATA_EDICA` | DATE | data da última edição (arquivo original) |
| `GEOM_AREA` | REAL | área do polígono (arquivo original) |
| `GEOM_LEN` | REAL | perímetro do polígono (arquivo original) |

## `alvaras_BaresRestaurantes_MediaAno_PortoAlegre_2015_2025`

Ano médio dos alvarás de bares e restaurantes por bairro. Arquivo: `bdPortoAlegre_geointeligencia.gpkg` · 128 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `geom` | MULTIPOLYGON | geometria |
| `OBJECTID` | INTEGER | identificador no arquivo original da Prefeitura |
| `CODIGO` | INTEGER | código do bairro |
| `NOME` | TEXT(20) | nome do bairro oficial |
| `EDITOR` | TEXT(30) | responsável pela última edição (arquivo original) |
| `DATA_EDICA` | DATE | data da última edição (arquivo original) |
| `GEOM_AREA` | REAL | área do polígono (arquivo original) |
| `GEOM_LEN` | REAL | perímetro do polígono (arquivo original) |
| `ANO_ALVARA_mean` | REAL | ano médio de emissão dos alvarás de bares e restaurantes no bairro (arredondado) |

## `KPIs_bairros_alvaras_BaresRestaurantes_2015_2025`

Contagens por período e KPIs de crescimento por bairro. Arquivo: `bdPortoAlegre_geointeligencia.gpkg` · 128 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `geom` | MULTIPOLYGON | geometria |
| `OBJECTID` | INTEGER | identificador no arquivo original da Prefeitura |
| `CODIGO` | INTEGER | código do bairro |
| `NOME` | TEXT(20) | nome do bairro oficial |
| `EDITOR` | TEXT(30) | responsável pela última edição (arquivo original) |
| `DATA_EDICA` | DATE | data da última edição (arquivo original) |
| `GEOM_AREA` | REAL | área do polígono (arquivo original) |
| `GEOM_LEN` | REAL | perímetro do polígono (arquivo original) |
| `TOTAL_ALVARAS_20152025` | REAL | nº de alvarás de bares e restaurantes não MEI no bairro, 2015–2025 |
| `BARESRESTAURANTES_2019` | REAL | nº de alvarás com ANO_ALVARA ≤ 2019 (pré-Covid, P1) |
| `BARESRESTAURANTES_2020` | REAL | nº de alvarás com ANO_ALVARA ≥ 2020 (pós-Covid, P2) |
| `KPI_CRESCIMENTO` | TEXT(40) | classe de dinamismo: Emergente forte/moderado/fraco, Consolidado em expansão, Estável, Em retração, Sem dinamismo observado |
| `KPI_CRESCIMENTO_LOG` | REAL | índice de aceleração relativa controlada: ln((P2+1)/(P1+1))·ln(P2+1) |

## `gi_output`

Getis-Ord Gi* sobre KPI_CRESCIMENTO_LOG (queen. 999 permutações). Arquivo: `bdPortoAlegre_geointeligencia.gpkg` · 128 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `geom` | MULTIPOLYGON | geometria |
| `OBJECTID` | INTEGER | identificador no arquivo original da Prefeitura |
| `CODIGO` | INTEGER | código do bairro |
| `NOME` | TEXT(20) | nome do bairro oficial |
| `EDITOR` | TEXT(30) | responsável pela última edição (arquivo original) |
| `DATA_EDICA` | DATE | data da última edição (arquivo original) |
| `GEOM_AREA` | REAL | área do polígono (arquivo original) |
| `GEOM_LEN` | REAL | perímetro do polígono (arquivo original) |
| `TOTAL_ALVARAS_20152025` | REAL | nº de alvarás de bares e restaurantes não MEI no bairro, 2015–2025 |
| `BARESRESTAURANTES_2019` | REAL | nº de alvarás com ANO_ALVARA ≤ 2019 (pré-Covid, P1) |
| `BARESRESTAURANTES_2020` | REAL | nº de alvarás com ANO_ALVARA ≥ 2020 (pós-Covid, P2) |
| `KPI_CRESCIMENTO` | TEXT(40) | classe de dinamismo: Emergente forte/moderado/fraco, Consolidado em expansão, Estável, Em retração, Sem dinamismo observado |
| `KPI_CRESCIMENTO_LOG` | REAL | índice de aceleração relativa controlada: ln((P2+1)/(P1+1))·ln(P2+1) |
| `Z_score` | REAL | estatística padronizada (Gi*: z > 0 hot spot, z < 0 cold spot; Moran: I local padronizado) |
| `p_value` | REAL | pseudo p-valor unicaudal (999 permutações) |
| `p_fdr` | REAL | p-valor ajustado por Benjamini-Hochberg (comparações múltiplas) |

## `local_morans_i_output`

Local Moran's I sobre KPI_CRESCIMENTO_LOG (queen. 999 permutações). Arquivo: `bdPortoAlegre_geointeligencia.gpkg` · 128 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `geom` | MULTIPOLYGON | geometria |
| `OBJECTID` | INTEGER | identificador no arquivo original da Prefeitura |
| `CODIGO` | INTEGER | código do bairro |
| `NOME` | TEXT(20) | nome do bairro oficial |
| `EDITOR` | TEXT(30) | responsável pela última edição (arquivo original) |
| `DATA_EDICA` | DATE | data da última edição (arquivo original) |
| `GEOM_AREA` | REAL | área do polígono (arquivo original) |
| `GEOM_LEN` | REAL | perímetro do polígono (arquivo original) |
| `TOTAL_ALVARAS_20152025` | REAL | nº de alvarás de bares e restaurantes não MEI no bairro, 2015–2025 |
| `BARESRESTAURANTES_2019` | REAL | nº de alvarás com ANO_ALVARA ≤ 2019 (pré-Covid, P1) |
| `BARESRESTAURANTES_2020` | REAL | nº de alvarás com ANO_ALVARA ≥ 2020 (pós-Covid, P2) |
| `KPI_CRESCIMENTO` | TEXT(40) | classe de dinamismo: Emergente forte/moderado/fraco, Consolidado em expansão, Estável, Em retração, Sem dinamismo observado |
| `KPI_CRESCIMENTO_LOG` | REAL | índice de aceleração relativa controlada: ln((P2+1)/(P1+1))·ln(P2+1) |
| `Z_score` | REAL | estatística padronizada (Gi*: z > 0 hot spot, z < 0 cold spot; Moran: I local padronizado) |
| `p_value` | REAL | pseudo p-valor unicaudal (999 permutações) |
| `q_value` | MEDIUMINT | quadrante do Local Moran's I: 1 = HH (alto-alto), 2 = LH, 3 = LL, 4 = HL |
| `p_fdr` | REAL | p-valor ajustado por Benjamini-Hochberg (comparações múltiplas) |

## `custo_deslocamento_por_galpao`

Tabela (sem geometria): estatísticas do custo de cada galpão até todos os destinos. Arquivo: `bdPortoAlegre_geointeligencia.gpkg` · 200 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `origin_id` | INTEGER | fid do ponto de aptidão (galpão) de origem |
| `count` | MEDIUMINT | nº de destinos (bares e restaurantes) alcançados pela rede |
| `unique` | MEDIUMINT | nº de valores distintos |
| `min` | REAL | menor custo (m) |
| `max` | REAL | maior custo (m) |
| `range` | REAL | amplitude (m) |
| `sum` | REAL | custo total de deslocamento (m) do galpão até todos os bares e restaurantes |
| `mean` | REAL | custo médio (m) |
| `median` | REAL | mediana (m) |
| `stddev` | REAL | desvio padrão (m) |
| `minority` | REAL | valor menos frequente |
| `majority` | REAL | valor mais frequente |
| `q1` | REAL | 1º quartil (m) |
| `q3` | REAL | 3º quartil (m) |
| `iqr` | REAL | intervalo interquartil (m) |

## `pontosAptidaoGalpoesIndustriais_custo`

Pontos de aptidão unidos ao custo de deslocamento (base do IDW). Arquivo: `bdPortoAlegre_geointeligencia.gpkg` · 200 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `geom` | POINT | geometria |
| `full_id` | TEXT | identificador OSM (tipo + id) |
| `osm_id` | TEXT | id do objeto no OpenStreetMap |
| `osm_type` | TEXT | tipo do objeto OSM (way, relation) |
| `building` | TEXT | tipo de edificação (OSM) |
| `name` | TEXT | nome (OSM) |
| `origin_id` | INTEGER | fid do ponto de aptidão (galpão) de origem |
| `count` | MEDIUMINT | nº de destinos (bares e restaurantes) alcançados pela rede |
| `unique` | MEDIUMINT | nº de valores distintos |
| `min` | REAL | menor custo (m) |
| `max` | REAL | maior custo (m) |
| `range` | REAL | amplitude (m) |
| `sum` | REAL | custo total de deslocamento (m) do galpão até todos os bares e restaurantes |
| `mean` | REAL | custo médio (m) |
| `median` | REAL | mediana (m) |
| `stddev` | REAL | desvio padrão (m) |
| `minority` | REAL | valor menos frequente |
| `majority` | REAL | valor mais frequente |
| `q1` | REAL | 1º quartil (m) |
| `q3` | REAL | 3º quartil (m) |
| `iqr` | REAL | intervalo interquartil (m) |
| *demais (24)* | TEXT | etiquetas (tags) do OpenStreetMap: `fabrica`, `layer`, `height`, `country`, `craft`, `roof:shape`, `roof:colour`, `description`, `shop`, `service`, `contact:website`, `phone` … — ver https://wiki.openstreetmap.org/wiki/Map_features |

## `areasIndustriais_PortoAlegre`

Prédios industriais do OSM (building=industrial). EPSG:10665. Arquivo: `bdPortoAlegre_geointeligencia.gpkg` · 200 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `geom` | MULTIPOLYGON | geometria |
| `full_id` | TEXT | identificador OSM (tipo + id) |
| `osm_id` | TEXT | id do objeto no OpenStreetMap |
| `osm_type` | TEXT | tipo do objeto OSM (way, relation) |
| `building` | TEXT | tipo de edificação (OSM) |
| `name` | TEXT | nome (OSM) |
| *demais (23)* | TEXT | etiquetas (tags) do OpenStreetMap: `fabrica`, `layer`, `height`, `country`, `craft`, `roof:shape`, `roof:colour`, `description`, `shop`, `service`, `contact:website`, `phone` … — ver https://wiki.openstreetmap.org/wiki/Map_features |

## `vias_PortoAlegre_OSM`

Rede viária do OSM (highway=*). EPSG:10665. Arquivo: `bdPortoAlegre_geointeligencia.gpkg` · 39.521 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `geom` | LINESTRING | geometria |
| `full_id` | TEXT | identificador OSM (tipo + id) |
| `osm_id` | TEXT | id do objeto no OpenStreetMap |
| `osm_type` | TEXT | tipo do objeto OSM (way, relation) |
| `highway` | TEXT | classe da via (OSM) |
| `oneway` | TEXT | mão única (OSM), quando informada |
| `name` | TEXT | nome (OSM) |
| `maxspeed` | TEXT | velocidade máxima (OSM), quando informada |
| *demais (266)* | TEXT | etiquetas (tags) do OpenStreetMap: `left`, `maxspeed:advisory`, `parking`, `maxwidth`, `area:highway`, `tiger:zip_right`, `tiger:zip_left`, `bus_bay`, `source:access`, `informal`, `traffic_calming`, `crossing:island` … — ver https://wiki.openstreetmap.org/wiki/Map_features |

## `mortescolera_final_1854`

Mortes por cólera. Soho 1854 (250 pontos). EPSG:32630. Arquivo: `CaseDrJohnSnow_Didatico.gpkg` · 250 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `geom` | POINT | geometria |
| `endereco_completo` | TEXT(255) | endereço moderno usado na geocodificação |
| `lon` | REAL | longitude WGS84 |
| `lat` | REAL | latitude WGS84 |
| `numero_mortes` | MEDIUMINT | número de mortes por cólera no endereço |

## `bombasdagua_1854`

Bombas d'água. Soho 1854 (8 pontos). EPSG:32630. Arquivo: `CaseDrJohnSnow_Didatico.gpkg` · 8 registros

| Campo | Tipo | Descrição |
|---|---|---|
| `fid` | INTEGER | identificador interno da feição (GeoPackage) |
| `geom` | POINT | geometria |
| `address_source` | TEXT(255) | endereço de entrada da geocodificação |
| `address_geocoded` | TEXT(255) | endereço retornado pelo geocodificador (Nominatim) |
| `lon` | REAL | longitude WGS84 |
| `lat` | REAL | latitude WGS84 |
