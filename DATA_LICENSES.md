# Fontes e licenças dos dados

| Conjunto | Onde está | Fonte | Licença / condições | Atribuição exigida |
|---|---|---|---|---|
| Alvarás de Porto Alegre 2015–2025 (CSV bruto, sem coordenadas) | Release `fonte_dados_abertos.zip` | Prefeitura de Porto Alegre, https://dadosabertos.poa.br (API CKAN) | Dados abertos; consulte a licença indicada na página do conjunto | "Fonte: Prefeitura Municipal de Porto Alegre — dadosabertos.poa.br" |
| Bairros oficiais (LC 12.112/2016) | Release `fonte_dados_abertos.zip` e `banco_dados_publico.zip` | Prefeitura de Porto Alegre (shapefile com metadados originais) | Dados abertos; consulte a licença indicada na página do conjunto | Idem |
| Vias, prédios industriais e pontos de aptidão (OpenStreetMap) | Release `banco_dados_publico.zip` | © colaboradores do OpenStreetMap, via QuickOSM/Overpass | **ODbL 1.0**: bases derivadas devem ser compartilhadas sob a mesma licença | "© colaboradores do OpenStreetMap" — https://www.openstreetmap.org/copyright |
| Resultados agregados por bairro (ano médio, KPIs, Gi*, Local Moran's I) | Release `banco_dados_publico.zip` | Produzidos para a disciplina a partir dos alvarás da Prefeitura | CC BY 4.0 | "Cereda Junior (2026), a partir de dados da Prefeitura de Porto Alegre" |
| Custo de deslocamento por galpão e superfície IDW | Release `banco_dados_publico.zip` | Produzidos para a disciplina (rede viária OSM + alvarás) | CC BY 4.0, base derivada do OSM sob ODbL | Cereda Junior (2026) e "© colaboradores do OpenStreetMap" |
| Case John Snow (mortes, bombas e resultados) | Release `john_snow_1854.zip` | Localizações da digitalização de **Robin Wilson** (2011) do mapa de John Snow (1854, domínio público), convertidas em endereços e **geocodificadas com Nominatim/OSM** | Reuso permitido pelo autor com crédito e link; coordenadas sob **ODbL** | "Dados derivados de Robin Wilson, https://johnsnow.rtwilson.com" e "© colaboradores do OpenStreetMap" |
| Alvarás geocodificados (pontos) usados em aula | **Não distribuído** (geocodifique a tabela pública; ver `docs/opcoes_de_geocodificacao.md`) | Geocodificação com Google Maps Platform | Termos de uso do Google restringem armazenamento e redistribuição | — |

## Observações

- Os resultados de Gi* e Moran usam permutações aleatórias (999). Os p-valores podem variar levemente ao recalcular.
- Os resultados derivados dos alvarás usam a **seleção corrigida** de bares e restaurantes (ver `NOTA_CORRECAO.md`).
- Os metadados completos (linhagem, extensão, contatos e restrições) de cada conjunto estão em `metadados/` (ISO 19115/19139).
