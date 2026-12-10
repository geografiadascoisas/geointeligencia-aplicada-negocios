# WebGIS local (Pilar 4: Orientação na decisão)

Ambiente usado na aula para publicar os KPIs na web: **PostGIS** (banco), **GeoServer** (servidor de mapas)
e **MapStore** (mapas, dashboards e story maps). As versões são as mesmas da aula: PostGIS 15 (3.3),
GeoServer 2.28.3 e MapStore 2026.01.02.

## 1. Subir os serviços

Requer o [Docker Desktop](https://www.docker.com/products/docker-desktop/) (reserve uns 6 GB de disco para as
imagens e 4 GB de memória livre). Na pasta `webgis`, rode:

```
docker compose up -d
```

Na primeira vez, o download das imagens leva alguns minutos. Depois de subir, o GeoServer e o MapStore levam
cerca de 1 minuto para responder.

| Serviço | Endereço | Login |
|---|---|---|
| PostGIS | `localhost:5432`, banco `gis` | `postgres` / `senha_segura` |
| GeoServer | http://localhost:8080/geoserver | `admin` / `senha_geoserver` |
| MapStore | http://localhost:8081/mapstore | `admin` / `admin` |

> As portas 5432, 8080 e 8081 precisam estar livres. Se você já tem um PostgreSQL instalado na 5432, pare-o
> antes ou troque a porta no `docker-compose.yml` (e na conexão do QGIS).

## 2. Passo a passo da aula (vídeo do Dia 2, bloco do Pilar 4)

1. **QGIS → PostGIS:** crie a conexão PostgreSQL (`localhost`, `5432`, banco `gis`, `postgres`/`senha_segura`).
2. Rode **Reproject Layer** na camada `KPIs_bairros_alvaras_BaresRestaurantes_2015_2025`, com destino
   **EPSG:3857** e saída direto no PostGIS (schema `public`), com o nome
   **`KPIs_Bairros_alvaras_BaresRestaurantes_2015-2025`**. É esse o nome que o projeto `Pilar04.qgz` procura.
   Na web, usa-se Web Mercator (EPSG:3857), não o EPSG:10665 de Porto Alegre.
3. **GeoServer:** crie um *Workspace* (na aula, `pucrs_geointeligencia`) e um *Store* PostGIS com host
   **`postgis`**, porta `5432`, banco `gis` (dentro do Docker o host é `postgis`, não `localhost`). Em seguida vá
   em *Layers → Add new layer*, publique a tabela e, em *Bounding Boxes*, use **Compute from data**.
4. Confira em *Layer Preview → OpenLayers*: devem aparecer os 128 bairros.
5. **MapStore:** faça login (`admin`/`admin`), abra o *Catalog*, clique em **+** e adicione um serviço **WFS**
   com o endereço `http://localhost:8080/geoserver/wfs`. Adicione a camada ao mapa, tematize (ex.: Natural Breaks
   em `TOTAL_ALVARAS_20152025`) e salve.
6. **Dashboard:** use os widgets de mapa, contador (nº de bairros, soma do KPI log), gráfico (bairro × total) e
   legenda, conectados ao mapa.
7. **Story map:** use título, parágrafos, mídia e geocarrossel com o mapa criado.

## 3. Parar e guardar o trabalho

- `docker compose down` para os serviços. Tudo fica guardado nos volumes do Docker: tabelas do PostGIS,
  configuração do GeoServer e mapas, dashboards e story maps do MapStore. No próximo `up`, tudo volta.
- `docker compose down -v` **apaga tudo** (volumes inclusive) para recomeçar do zero.

O arquivo `mapstore/geostore-datasource-ovr.properties` faz o MapStore gravar o seu banco interno no volume.
Sem ele, a imagem oficial guarda os mapas dentro do container e eles se perdem quando o container é recriado.

> Ambiente testado de ponta a ponta em 10/12/2026 (Docker Desktop 29.5, Windows 11, QGIS 3.44.11):
> carga no PostGIS pelo QGIS, abertura do `Pilar04.qgz`, publicação no GeoServer (WMS/WFS), camada WFS no
> MapStore pelo navegador, dashboard e story map, e persistência após recriar os containers.
