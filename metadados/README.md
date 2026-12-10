# Metadados (ISO 19115)

Um registro por conjunto de dados, em dois formatos:

- `*.yml`: fonte editável no formato MCF do [pygeometa](https://geopython.github.io/pygeometa/);
- `*.xml`: **ISO 19139** (codificação XML da ISO 19115), pronto para catálogos (GeoNetwork, INDE etc.).

Para regenerar o XML depois de editar o YAML:

```
pip install pygeometa
pygeometa metadata generate bairros_portoalegre_2016.yml --schema=iso19139 --output=bairros_portoalegre_2016.xml
```

Os mesmos metadados estão gravados dentro dos GeoPackages e aparecem no QGIS em *Propriedades da camada → Metadados*.

| Registro | Conjunto | Acesso |
|---|---|---|
| `alvaras_poa_2015_2025_csv` | Alvarás 2015–2025 (tabela bruta) | Público |
| `alvaras_poa_2015_2025_geocodificados` | Alvarás geocodificados (pontos) | Não distribuído (descreve a geocodificação feita em aula) |
| `bairros_portoalegre_2016` | Bairros oficiais | Público |
| `osm_vias_areas_industriais_poa` | Vias, áreas industriais e pontos de aptidão (OSM) | Público (ODbL) |
| `kpis_bares_restaurantes_bairros` | Ano médio, KPIs, Gi*, Local Moran's I por bairro | Público |
| `custo_deslocamento_galpoes` | Custo de deslocamento por galpão e IDW | Público |
| `john_snow_1854` | Case John Snow | Público |
