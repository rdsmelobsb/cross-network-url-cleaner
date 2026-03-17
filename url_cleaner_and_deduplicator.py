import pandas as pd
import re
import gspread
import os
from google.colab import auth
from google.auth import default
from googleapiclient.discovery import build

# Autenticação Google Colab
auth.authenticate_user()
creds, _ = default()

# --- CARREGAMENTO DE DADOS ---
# Autoriza o gspread
gc = gspread.authorize(creds)

# CONFIGURAÇÃO
spreadsheet_id = os.environ.get('SPREADSHEET_ID')
sheet_name = 'LINKS_DUPLICADOS'

# Abre a planilha
sheet = gc.open_by_key(spreadsheet_id).worksheet(sheet_name)

# Puxa os dados apenas UMA vez para economizar chamadas na API
data = sheet.get_all_values()
df = pd.DataFrame(data[1:], columns=data[0])

# --- LIMPEZA DE URLS (Pipeline Otimizado) ---

def clean_url(url):
    """Limpa a URL removendo protocolos, www, parâmetros e paths"""
    url = str(url).strip()
    
    # Remove http://, https:// e www.
    url = re.sub(r'^(https?://)?(www\.)?', '', url)
    
    # Remove tudo após: '/' (paths), '?' ou '&' (parâmetros)
    url = re.split(r'[/?&]', url)[0]
    
    return url

# Aplica a limpeza direto na criação da coluna, sem criar colunas intermediárias
df['Final_URL'] = df['url'].apply(clean_url)

# Seleciona apenas o que importa e remove duplicatas exatas na mesma rede
df_tratado = df[['REDE', 'Final_URL', 'CATEGORIA']].drop_duplicates().copy()

# --- ORDENAÇÃO E CONTAGEM (Modo Pandas Vetorizado) ---

# Conta o número de URLs únicas por REDE (cria a coluna 'qtd' instantaneamente)
df_tratado['qtd'] = df_tratado.groupby('REDE')['Final_URL'].transform('count')

# Ordena pelas redes com MENOS sites primeiro
df_tratado = df_tratado.sort_values(by=['qtd', 'REDE'], ascending=[True, True])

# --- DEFINIÇÃO DO STATUS FINAL ---

# Define padrão como NEGATIVAR
df_tratado['STATUS'] = 'NEGATIVAR'

# Identifica as URLs duplicadas. O keep='first' diz ao Pandas para olhar a primeira 
# vez que a URL aparece (que será da menor rede, pois ordenamos antes) e não marcar ela como duplicada.
# Então, quem NÃO é duplicata (~) ganha o status 'MANTER'.
df_tratado.loc[~df_tratado.duplicated(subset=['Final_URL'], keep='first'), 'STATUS'] = 'MANTER'

# Resumo visual no console
resumo = df_tratado.groupby(['REDE', 'STATUS']).size().reset_index(name='Quantidade')
print(resumo)

# --- EXPORTAÇÃO DOS ARQUIVOS ---

# Salva um Excel para cada Rede iterando pelo groupby
for rede, grupo in df_tratado.groupby('REDE'):
    nome_arquivo = f'{rede}.xlsx'
    grupo.drop(columns=['qtd']).to_excel(nome_arquivo, index=False)
    print(f"Arquivo {nome_arquivo} exportado com sucesso!")
