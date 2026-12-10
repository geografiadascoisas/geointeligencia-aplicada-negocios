# Opções de geocodificação

No Pilar 1, os 63.370 alvarás da Prefeitura (tabela `alvaras_poa_2015_2025.csv`) só têm **logradouro e bairro**:
não há número nem coordenadas. Para colocá-los no mapa é preciso **geocodificar**. Escolher o serviço faz parte
do exercício: compare **precisão, custo, limites e licença** antes de decidir.

> ⚠️ Preços, cotas e termos mudam com frequência. Confira as condições atuais de cada serviço antes de usar.

| Opção | Tipo | Custo | Pode guardar e republicar os resultados? | Quando usar |
|---|---|---|---|---|
| **[geocodebr](https://github.com/ipeaGIT/geocodebr)** (IPEA) + **CNEFE/IBGE** | Local (pacote R), base de endereços do Censo 2022 | Gratuito | Sim (dados públicos do IBGE) | Melhor opção aberta para endereços brasileiros; sem limite de consultas |
| **[Nominatim](https://nominatim.org)** público (OpenStreetMap) | API | Gratuito | Sim, sob ODbL (com atribuição) | Volumes pequenos. A [política de uso](https://operations.osmfoundation.org/policies/nominatim/) limita a 1 consulta/s e desencoraja lotes grandes; para 63 mil endereços, use instância própria (Docker) |
| **[OpenCage](https://opencagedata.com)**, **[LocationIQ](https://locationiq.com)**, **[Geoapify](https://www.geoapify.com)** | API sobre dados abertos (OSM e outros) | Cota gratuita diária, depois pago | Em geral sim; verifique os termos | Meio-termo entre facilidade de uso e licença aberta |
| **[Google Geocoding API](https://developers.google.com/maps/documentation/geocoding)** | API | Cota gratuita mensal, depois pago | **Restrito** pelos termos do Google Maps Platform | Costuma ter a melhor precisão em endereços urbanos; os resultados não podem ser redistribuídos livremente |
| **[ArcGIS World Geocoding](https://developers.arcgis.com/documentation/mapping-and-location-services/geocoding/)** | API | Pago (créditos) | Só na modalidade paga de armazenamento (*stored*) | Integração com o ecossistema Esri |
| **Plugins do QGIS** (MMQGIS, GeoCoding etc.) | Dentro do QGIS | Depende do serviço usado | Depende do serviço | Sem programar, para volumes pequenos |

## Montando o endereço

O cadastro não traz o número do estabelecimento, então o endereço de entrada fica assim:

```
<LOGRADOURO>, <BAIRRO>, Porto Alegre, RS, Brasil
```

Sempre informe **cidade e UF**: "Rua 15 de Novembro" existe em centenas de municípios. Sem número, o ponto cai
no logradouro (centro da rua ou do trecho), não no imóvel. Isso não atrapalha análises agregadas por bairro,
mas deve ser registrado nos metadados como limitação de precisão.

## Depois de geocodificar

1. Exporte o resultado com longitude e latitude em **EPSG:4326**, por exemplo em GeoJSON ou CSV.
2. No QGIS, grave no banco (`banco_dados/bdPortoAlegre_geointeligencia.gpkg`) e reprojete para **EPSG:4326 → EPSG:10665**,
   o sistema oficial de Porto Alegre (*Reproject Layer*), com o nome `alvaras_PortoAlegre_2015_2025`. Assim os
   projetos `Pilar01.qgz` e `Pilar02.qgz` encontram a camada.
3. Avalie a qualidade: quantos endereços falharam, quantos caíram fora de Porto Alegre e quantos ficaram empilhados
   no mesmo ponto. Registre isso nos metadados da camada.

## Privacidade (LGPD)

Alvarás são dados públicos. Ao geocodificar **endereços de clientes ou pessoas**, lembre que você está enviando
dados pessoais a terceiros (o provedor do serviço) e que eles podem ficar em logs e caches. Prefira soluções
locais (geocodebr, Nominatim próprio) e minimize o que é enviado.
