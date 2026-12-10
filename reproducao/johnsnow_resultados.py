"""Regenera os resultados do case John Snow com os modelos da aula (rodar com python-qgis-ltr.bat).

O LFTools exige interface gráfica ao iniciar como plugin; aqui registramos apenas o seu
provedor de algoritmos para rodar sem interface.
"""
import os
import sys
from pathlib import Path

from qgis.core import QgsApplication, QgsProcessingModelAlgorithm

sys.stdout.reconfigure(encoding="utf-8")
PLUGINS = Path(os.environ["QGIS_CUSTOM_CONFIG_PATH"]) / "profiles" / "default" / "python" / "plugins"
MODELS = Path(__file__).resolve().parent.parent / "models"
GPKG = Path(sys.argv[1])           # cópia do CaseDrJohnSnow_Didatico.gpkg no pacote
HEATMAP = Path(sys.argv[2])        # raster de saída do heatmap

app = QgsApplication([], False)
app.initQgis()
sys.path.insert(0, str(PLUGINS))
sys.path.insert(0, str(Path(os.environ.get("QGIS_PREFIX", r"C:\Program Files\QGIS 3.44.11")) / "apps" / "qgis-ltr" / "python" / "plugins"))
import processing  # noqa: E402
from processing.core.Processing import Processing  # noqa: E402
Processing.initialize()
from lftools.lftools_provider import LFToolsProvider  # noqa: E402
LFTOOLS = LFToolsProvider()  # manter referência, senão o Python descarta o provedor
QgsApplication.processingRegistry().addProvider(LFTOOLS)

L = lambda n: f"{GPKG}|layername={n}"
O = lambda n: f"ogr:dbname='{GPKG}' table=\"{n}\" (geom)"

m = QgsProcessingModelAlgorithm()
m.fromFile(str(MODELS / "estatistica_espacial.model3"))
params = {"entrada": L("mortescolera_final_1854"), "peso": "numero_mortes"}
for d in m.destinationParameterDefinitions():
    nome = d.name().split(":")[-1]
    params[d.name()] = str(HEATMAP) if nome == "heatmap_kernel" else O(nome)
    print("saída:", d.name(), "->", params[d.name()])
processing.run(m, params)

m2 = QgsProcessingModelAlgorithm()
m2.fromFile(str(MODELS / "distance_matrix_v1.model3"))
p2 = {"input": L("mortescolera_final_1854"), "input_id": "fid", "target": L("bombasdagua_1854"), "target_id": "fid"}
for d in m2.destinationParameterDefinitions():
    p2[d.name()] = O(d.name().split(":")[-1])
processing.run(m2, p2)
print("concluído")
app.exitQgis()


