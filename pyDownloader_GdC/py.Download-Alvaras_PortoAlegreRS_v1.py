import requests
import pandas as pd
import urllib.parse

# Configurações do Recurso (Cadastro de Alvarás - DataPOA)
resource_id = '8bf09aa3-15bb-4eaa-9f3e-5b0364ece6a7'
base_url = 'https://dadosabertos.poa.br/api/3/action/datastore_search_sql'

# 1. Definição da Query SQL para o recorte temporal
# O filtro busca registros entre o início de 2015 e o fim de 2025
sql_query = f'''
SELECT * FROM "{resource_id}" 
WHERE "data_emissao_alvara" >= '2015-01-01' 
AND "data_emissao_alvara" <= '2025-12-31'
ORDER BY "data_emissao_alvara" DESC
'''

# 2. Codificação da URL para a requisição
params = {'sql': sql_query}
url = f"{base_url}?{urllib.parse.urlencode(params)}"

try:
    print(f"Iniciando download dos dados (Recorte: 2015-2025)...")
    response = requests.get(url)
    response.raise_for_status()
    
    data = response.json()
    
    if data['success']:
        # 3. Conversão para DataFrame
        df_alvaras = pd.DataFrame(data['result']['records'])
        
        # Exibição de metadados para conferência
        print("\n--- DOWNLOAD CONCLUÍDO ---")
        print(f"Total de registros obtidos: {len(df_alvaras)}")
        
        # Verificação rápida das colunas do dicionário de dados
        # Campos como atividade, area, mei e bairro 
        print("\nColunas capturadas:")
        print(df_alvaras.columns.tolist())
        
        # Salvar para uso posterior no QGIS ou análise
        df_alvaras.to_csv('alvaras_poa_2015_2025.csv', index=False, encoding='utf-8-sig')
        print("\nArquivo 'alvaras_poa_2015_2025.csv' gerado com sucesso.")
        
    else:
        print("Erro na API: O retorno indicou insucesso.")

except Exception as e:
    print(f"Erro durante a execução: {e}")