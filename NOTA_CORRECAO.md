# Nota: correção na seleção de bares e restaurantes (Pilar 2)

Na aula, a seleção foi escrita assim:

```sql
"MEI" = 0 AND "ATIVIDADE" LIKE 'BARES%' OR "ATIVIDADE" LIKE 'RESTAURANTE%'
```

Em SQL (e nas expressões do QGIS) o `AND` é avaliado **antes** do `OR`. Sem parênteses, a expressão
significa "bares que não são MEI **ou** qualquer restaurante", e por isso 16 restaurantes MEI
entraram na seleção. O material deste pacote usa a versão corrigida:

```sql
"MEI" = 0 AND ("ATIVIDADE" LIKE 'BARES%' OR "ATIVIDADE" LIKE 'RESTAURANTE%')
```

**O que muda em relação ao vídeo:**

| | Na aula | Neste material |
|---|---|---|
| Bares e restaurantes (não MEI) | 1.558 | **1.542** |
| Até 2019 (P1) | 251 | 251 |
| A partir de 2020 (P2) | 1.307 | 1.291 |
| Melhor galpão (Pilar 3) | ID 119, 7.637 km | ID 119, 7.546 km |
| Pior galpão (Pilar 3) | ID 14, 39.002 km | ID 14, 38.638 km |
| Redução da quilometragem | 80,4% | 80,5% |

Só 3 bairros mudam de classe no KPI de crescimento (Morro Santana e Lomba do Pinheiro passam de
*Emergente moderado* para *Emergente fraco*; Cel. Aparício Borges passa de *Emergente fraco* para
*Sem dinamismo observado*). No Local Moran's I, 3 bairros periféricos mudam de quadrante
(Passo das Pedras, Jardim Itu, Vila João Pessoa). As conclusões da aula se mantêm.

Fica a lição, que é a mesma do Pilar 1 (*garbage in, garbage out*): **sempre confira se a consulta
retorna o que você pretendia**, por exemplo contando os registros por atividade e por MEI antes de seguir.
