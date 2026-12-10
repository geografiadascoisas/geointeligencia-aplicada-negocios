# Temporal HUD (v0.0.8, experimental)

Exibe sobre o mapa um rótulo configurável com o ano e o semestre durante animações temporais do QGIS. Na aula,
foi usado na animação dos alvarás de funerárias (Pilar 1).

- **Requer QGIS 4.** Não instala no QGIS 3.x. No 3.44 a animação funciona normalmente pelo controle temporal do
  QGIS, só sem o rótulo.
- **Instalação:** compacte a pasta `temporal_hud_qgis4` em um `.zip` e use *Complementos → Gerenciar e instalar →
  Instalar a partir do ZIP*.
- Não acessa a rede nem os dados das camadas; só lê o intervalo temporal do mapa.

Para o **Hotspot Analysis** (Gi* e Local Moran's I), use o repositório oficial:
https://github.com/geografiadascoisas/HotSpotAnalysis_Plugin
