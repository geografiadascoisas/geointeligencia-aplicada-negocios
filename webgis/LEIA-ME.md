# WebGIS local (Pilar 4: Orientação na decisão)

Ambiente usado na aula para publicar os KPIs na web: **PostGIS** (banco), **GeoServer** (servidor de mapas)
e **MapStore** (mapas, dashboards e story maps).

## 1. Subir os serviços

Requer o [Docker Desktop](https://www.docker.com/products/docker-desktop/). Na pasta `webgis`, rode:

```
docker compose up -d
```

Na primeira vez o download das imagens leva alguns minutos.

| Serviço | Endereço | Login |
|---|---|---|
| PostGIS | `localhost:5432`, banco `gis` | `postgres` / `senha_segura` |
| GeoServer | http://localhost:8080/geoserver | `admin` / `geoserver` |
| MapStore | http://localhost:8081/mapstore | `admin` / `admin` |

> Na aula o MapStore rodava em outra porta. Aqui ele fica na **8081** para não conflitar com o GeoServer (8080).

## 2. Passo a passo da aula (vídeo do Dia 2, bloco do Pilar 4)

1. **QGIS → PostGIS:** crie a conexão PostgreSQL (`localhost`, `5432`, `gis`, `postgres`/`senha_segura`).
2. Rode **Reproject Layer** na camada `KPIs_bairros_alvaras_BaresRestaurantes_2015_2025`, com destino **EPSG:3857**
   e saída direto no PostGIS (schema `public`). Na web, usa-se Web Mercator, não o EPSG:10665 de Porto Alegre.
3. **GeoServer:** crie um *Store* PostGIS apontando para `postgis:5432` (dentro do Docker o host é `postgis`,
   não `localhost`). Em seguida vá em *Layers → Add new layer*, publique a tabela e, em *Bounding Boxes*,
   use **Compute from data**.
4. Confira em *Layer Preview → OpenLayers*.
5. **MapStore:** crie um mapa e adicione um catálogo **WFS** com o endereço `http://localhost:8080/geoserver/wfs`.
   Depois adicione a camada, tematize (ex.: Natural Breaks em `TOTAL_ALVARAS_20152025`) e salve.
6. **Dashboard:** use os widgets de mapa, contador (nº de bairros, soma do KPI log), gráfico (bairro × total) e
   legenda, conectados ao mapa.
7. **Story map:** use título, parágrafos, mídia e geocarrossel com o mapa criado.

Para parar: `docker compose down` (os dados ficam nos volumes; `docker compose down -v` apaga tudo).
