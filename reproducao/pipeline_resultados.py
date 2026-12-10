"""Reproduz, via qgis_process (QGIS + plugins QNEAT3 e Hotspot Analysis), a cadeia de análises dos Pilares 2 e 3 da aula.

Uso (Python comum, chama o QGIS por linha de comando):
    python pipeline_resultados.py <banco_saida.gpkg> <aula|corrigida> <raster_saida.tif>

Parâmetros dos algoritmos copiados do histórico de processamento do QGIS usado em aula (10/06/2026).
"""
import json
import subprocess
import sys
import os
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
# Instalação do QGIS: ajuste a variável de ambiente QGIS_PREFIX se o seu QGIS estiver em outro lugar.
QGIS = Path(os.environ.get("QGIS_PREFIX", r"C:\Program Files\QGIS 3.44.11"))

QP = QGIS / "bin" / "qgis_process-qgis-ltr.bat"
OGR2OGR = QGIS / "bin" / "ogr2ogr.exe"
# Banco COMPLETO (com os pontos dos alvarás, gerados pela sua geocodificação da tabela pública).
ORIGEM = Path(os.environ.get("BANCO_COMPLETO", REPO / "banco_dados" / "bdPortoAlegre_geointeligencia.gpkg"))

SELECAO = {
    # exatamente como em aula: sem parênteses, o AND é avaliado antes do OR
    "aula": "\"MEI\" = 0 AND \"ATIVIDADE\" LIKE 'BARES%' OR \"ATIVIDADE\" LIKE 'RESTAURANTE%'",
    "corrigida": "\"MEI\" = 0 AND (\"ATIVIDADE\" LIKE 'BARES%' OR \"ATIVIDADE\" LIKE 'RESTAURANTE%')",
}
BASE = ["geocodificado_128fc83fa52d44f2bcc3ee8462204a13", "alvaras_PortoAlegre_2015_2025", "bairros_PortoAlegre_2016",
        "building_industrial_porto_alegre_rs", "areasIndustriais_PortoAlegre", "pontosAptidaoGalpoesIndustriais",
        "highway_porto_alegre_rs", "vias_PortoAlegre_OSM"]

KPI_CASE = """CASE
  WHEN "BARESRESTAURANTES_2019" = 0 AND "BARESRESTAURANTES_2020" >= 10 THEN 'Emergente forte'
  WHEN "BARESRESTAURANTES_2019" = 0 AND "BARESRESTAURANTES_2020" BETWEEN 3 AND 9 THEN 'Emergente moderado'
  WHEN "BARESRESTAURANTES_2019" = 0 AND "BARESRESTAURANTES_2020" BETWEEN 1 AND 2 THEN 'Emergente fraco'
  WHEN "BARESRESTAURANTES_2019" > 0 AND "BARESRESTAURANTES_2020" > "BARESRESTAURANTES_2019" THEN 'Consolidado em expansão'
  WHEN "BARESRESTAURANTES_2019" > 0 AND "BARESRESTAURANTES_2020" = "BARESRESTAURANTES_2019" THEN 'Estável'
  WHEN "BARESRESTAURANTES_2019" > 0 AND "BARESRESTAURANTES_2020" < "BARESRESTAURANTES_2019" THEN 'Em retração'
  WHEN "BARESRESTAURANTES_2019" = 0 AND "BARESRESTAURANTES_2020" = 0 THEN 'Sem dinamismo observado'
  ELSE 'Verificar'
END"""
KPI_LOG = """ln(("BARESRESTAURANTES_2020" + 1.0) / ("BARESRESTAURANTES_2019" + 1.0)) * ln("BARESRESTAURANTES_2020" + 1.0)"""
HOTSPOT = dict(WEIGHTS_TYPE=2, BINARY_WEIGHTS=True, DISTANCE_METRIC=0, OPTIMIZE=False, PERMUTATIONS=999, TWO_TAILED=False)
EXTENT = "271062.949100000,298900.245600000,1650035.887400000,1687546.462300000 [EPSG:10665]"


def run(alg, **inputs):
    env = dict(os.environ, QGIS_CUSTOM_CONFIG_PATH=os.environ.get("QGIS_CFG", ""), PROJ_DATA=str(QGIS / "share" / "proj"))
    p = subprocess.run([str(QP), "--json", "run", alg, "-"], input=json.dumps({"inputs": inputs}),
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    txt = p.stdout[p.stdout.find("{"):]
    try:
        res = json.loads(txt)
    except json.JSONDecodeError:
        sys.exit(f"[ERRO] {alg}\n{p.stdout[-3000:]}\n{p.stderr[-3000:]}")
    print(f"  ok  {alg}", flush=True)
    return res.get("results", {})


def main(gpkg, modo, tif):
    gpkg, tif = Path(gpkg), Path(tif)
    if gpkg.exists():
        gpkg.unlink()
    L = lambda nome: f"{gpkg}|layername={nome}"
    O = lambda nome: f"ogr:dbname='{gpkg}' table=\"{nome}\" (geom)"
    tmp = gpkg.with_name(gpkg.stem + "_tmp.gpkg")
    if tmp.exists():
        tmp.unlink()
    _n = iter(range(100))
    def T():  # saída intermediária (memória não persiste entre chamadas do qgis_process)
        return f"ogr:dbname='{tmp}' table=\"t{next(_n)}\" (geom)"
    def R(res):  # caminho da camada gerada em T()
        return res["OUTPUT"]

    print(f"[{modo}] copiando camadas de base", flush=True)
    for i, lyr in enumerate(BASE):
        subprocess.run([str(OGR2OGR), "-f", "GPKG", *(["-update"] if i else []), str(gpkg), str(ORIGEM), lyr], check=True)

    print("Pilar 2: seleção, ano, médias, contagens, KPIs", flush=True)
    sel = run("native:extractbyexpression", INPUT=L("alvaras_PortoAlegre_2015_2025"), EXPRESSION=SELECAO[modo], OUTPUT=T())["OUTPUT"]
    run("native:fieldcalculator", INPUT=sel, FIELD_NAME="ANO_ALVARA", FIELD_TYPE=1, FIELD_LENGTH=0, FIELD_PRECISION=0,
        FORMULA='to_int(left("DATA_EMISSAO_ALVARA", 4))', OUTPUT=O("alvaras_BaresRestaurantes_PortoAlegre_2015_2025"))
    BR = L("alvaras_BaresRestaurantes_PortoAlegre_2015_2025")

    media = run("native:joinbylocationsummary", INPUT=L("bairros_PortoAlegre_2016"), JOIN=BR, PREDICATE=[0],
                JOIN_FIELDS=["ANO_ALVARA"], SUMMARIES=[6], DISCARD_NONMATCHING=False, OUTPUT=T())["OUTPUT"]
    run("native:fieldcalculator", INPUT=media, FIELD_NAME="ANO_ALVARA_mean", FIELD_TYPE=0, FIELD_LENGTH=0, FIELD_PRECISION=0,
        FORMULA='round("ANO_ALVARA_mean")', OUTPUT=O("alvaras_BaresRestaurantes_MediaAno_PortoAlegre_2015_2025"))

    p1 = run("native:extractbyexpression", INPUT=BR, EXPRESSION='"ANO_ALVARA" <= 2019', OUTPUT=T())["OUTPUT"]
    p2 = run("native:extractbyexpression", INPUT=BR, EXPRESSION='"ANO_ALVARA" >= 2020', OUTPUT=T())["OUTPUT"]
    c0 = run("native:countpointsinpolygon", POLYGONS=L("bairros_PortoAlegre_2016"), POINTS=BR, FIELD="TOTAL_ALVARAS_20152025", OUTPUT=T())["OUTPUT"]
    c1 = run("native:countpointsinpolygon", POLYGONS=c0, POINTS=p1, FIELD="BARESRESTAURANTES_2019", OUTPUT=T())["OUTPUT"]
    c2 = run("native:countpointsinpolygon", POLYGONS=c1, POINTS=p2, FIELD="BARESRESTAURANTES_2020", OUTPUT=T())["OUTPUT"]
    k1 = run("native:fieldcalculator", INPUT=c2, FIELD_NAME="KPI_CRESCIMENTO", FIELD_TYPE=2, FIELD_LENGTH=40, FIELD_PRECISION=0,
             FORMULA=KPI_CASE, OUTPUT=T())["OUTPUT"]
    run("native:fieldcalculator", INPUT=k1, FIELD_NAME="KPI_CRESCIMENTO_LOG", FIELD_TYPE=0, FIELD_LENGTH=0, FIELD_PRECISION=0,
        FORMULA=KPI_LOG, OUTPUT=O("KPIs_bairros_alvaras_BaresRestaurantes_2015_2025"))
    KPI = L("KPIs_bairros_alvaras_BaresRestaurantes_2015_2025")

    run("hotspotanalysis:getisordgistar", INPUT=KPI, FIELD="KPI_CRESCIMENTO_LOG", ROW_STANDARDIZE=True, OUTPUT=O("gi_output"), **HOTSPOT)
    run("hotspotanalysis:moranlocal", INPUT=KPI, FIELD="KPI_CRESCIMENTO_LOG", ROW_STANDARDIZE=False, OUTPUT=O("local_morans_i_output"), **HOTSPOT)

    print("Pilar 3: matriz OD (QNEAT3, alguns minutos), custo por galpão, IDW", flush=True)
    od = run("qneat3:OdMatrixFromLayersAsLines", INPUT=L("vias_PortoAlegre_OSM"), STRATEGY=0, ENTRY_COST_CALCULATION_METHOD=1,
        DIRECTION_FIELD="", VALUE_FORWARD="", VALUE_BACKWARD="", VALUE_BOTH="", DEFAULT_DIRECTION=2, SPEED_FIELD="",
        DEFAULT_SPEED=5, TOLERANCE=0, MATRIX_GEOMETRY_TYPE=1,
        FROM_POINT_LAYER=L("pontosAptidaoGalpoesIndustriais"), FROM_ID_FIELD="fid",
        TO_POINT_LAYER=BR, TO_ID_FIELD="fid", OUTPUT=T())["OUTPUT"]  # ~1,4 GB com as rotas: fica só no rascunho
    run("qgis:statisticsbycategories", INPUT=od, VALUES_FIELD_NAME="total_cost",
        CATEGORIES_FIELD_NAME=["origin_id"], OUTPUT=f"ogr:dbname='{gpkg}' table=\"custo_deslocamento_por_galpao\"")
    run("native:joinattributestable", INPUT=L("pontosAptidaoGalpoesIndustriais"), FIELD="fid",
        INPUT_2=L("custo_deslocamento_por_galpao"), FIELD_2="origin_id", FIELDS_TO_COPY=[], METHOD=1, DISCARD_NONMATCHING=False,
        PREFIX="", OUTPUT=O("pontosAptidaoGalpoesIndustriais_custo"))
    # índice do campo "sum" na camada unida (o IDW recebe o índice, não o nome)
    import sqlite3
    cols = [r[1] for r in sqlite3.connect(gpkg).execute('pragma table_info("pontosAptidaoGalpoesIndustriais_custo")') if r[1] != "geom"]
    idx = cols.index("sum")
    run("qgis:idwinterpolation", INTERPOLATION_DATA=f"{L('pontosAptidaoGalpoesIndustriais_custo')}::~::0::~::{idx}::~::0",
        DISTANCE_COEFFICIENT=2, EXTENT=EXTENT, PIXEL_SIZE=50, OUTPUT=str(tif))
    tmp.unlink()
    print("concluído:", gpkg, tif, flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:4])


