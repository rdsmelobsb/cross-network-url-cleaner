# Smart URL Cleaner & Network Deduplicator 📊

Este repositório contém um pipeline de ETL desenvolvido em Python para o processamento, normalização e desduplicação de URLs extraídas diretamente do Google Sheets. O projeto foi desenhado para resolver conflitos de domínios entre diferentes redes, aplicando regras de negócio automatizadas.

## 🚀 Funcionalidades

- **Integração Nativa:** Conexão direta com Google Sheets via `gspread` e `google-auth`.
- **Normalização com Regex:** Limpeza de URLs (remoção de protocolos, subdomínios `www`, caminhos internos e parâmetros de tracking).
- **Lógica de Deduplicação Inteligente:** - Identifica domínios que aparecem em múltiplas redes simultaneamente.
    - Prioriza a rede de menor volume (menor quantidade de sites) com o status `MANTER`.
    - Marca automaticamente as redes maiores como `NEGATIVAR` para aquele domínio específico.
- **Exportação Segmentada:** Gera arquivos Excel (.xlsx) individuais para cada rede processada.

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Pandas:** Manipulação e tratamento de dados vetorizados.
- **Regex (re):** Padronização de strings.
- **Gspread:** Interface com Google Sheets API.
- **Google Colab:** Ambiente de execução em nuvem.

## 📋 Regra de Negócio (Deduplicação)

O script segue a seguinte hierarquia para garantir a eficiência das redes:
1. O pipeline agrupa os domínios por rede.
2. Conta o tamanho total de cada rede (frequência).
3. Ordena as redes da menor para a maior.
4. Se o domínio `exemplo.com` existir na **Rede A (10 sites)** e na **Rede B (100 sites)**, o script atribuirá:
    - **Rede A:** `MANTER`
    - **Rede B:** `NEGATIVAR`

## ⚙️ Como Usar

1. **Configuração da Planilha:**
   - Certifique-se de que sua planilha Google possui as colunas: `url`, `REDE` e `CATEGORIA`.
   - No script, altere o `spreadsheet_id` para o ID da sua planilha.

2. **Autenticação:**
   - Ao rodar no Google Colab, o script solicitará permissão para acessar sua conta Google.

3. **Execução:**
   - Execute as células do notebook. Os arquivos finais aparecerão na barra lateral de arquivos do Colab, prontos para download.

## 📊 Estrutura do Repositório

```text
├── smart_url_cleaner.py  # Script principal de processamento
├── README.md             # Documentação do projeto
└── .gitignore            # Arquivos ignorados (ex: arquivos gerados)
