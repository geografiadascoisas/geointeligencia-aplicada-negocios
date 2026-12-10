# pyDownloader_GdC

Download dos alvarás de Porto Alegre pela API de dados abertos da Prefeitura, mais uma análise exploratória.

```
pip install requests pandas matplotlib
python py.Download-Alvaras_PortoAlegreRS_v1.py   # gera alvaras_poa_2015_2025.csv
python py.EDA_Alvaras.py                         # gera eda_alvaras_overview.png
```

O CSV usado em aula (baixado em 09/06/2026) está no Release (`fonte_dados_abertos.zip`). Um download novo pode
trazer pequenas diferenças, porque a base da Prefeitura é atualizada.

Próximo passo: geocodificar. Veja `docs/opcoes_de_geocodificacao.md`.

> 🔒 O geocodificador usado em aula está disponível apenas para alunos matriculados, na plataforma PUCRS Online.
