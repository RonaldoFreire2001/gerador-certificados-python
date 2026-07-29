# Gerador de Certificados Automático em Python

Este projeto automatiza a geração de certificados personalizados a partir de uma planilha Excel e um modelo de certificado em PDF. O script foi desenvolvido para eliminar o trabalho manual em tarefas repetitivas de gestão acadêmica e eventos.

## 📁 Estrutura do Repositório

* `gerar_certificados.py`: Script principal para gerar certificados.
* `modelo_certificado.pdf`: Modelo genérico de certificado PDF com as marcações de coordenadas.
* `dados_exemplo.xlsx`: Planilha com dados 100% fictícios para demonstração.
* `certificados_gerados/`: Pasta contendo os PDFs de exemplo gerados pelo script.
* `.gitignore`: Arquivo para excluir dados sensíveis e pastas locais.

## 🔧 Como Usar

1. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Execute o gerador (usando os dados de exemplo):**
   ```bash
   python gerar_certificados.py
   ```

3. **Verifique os resultados:**
   Os certificados gerados em massa estarão disponíveis na pasta `certificados_gerados/`, nomeados individualmente.

## 📋 Formato Esperado da Planilha

O script busca automaticamente pelas seguintes colunas:
| Participante | Qualificação / Atividade | Carga Horária | Data | Local |

## 🛠️ Como adaptar para o seu projeto

Este script serve como uma base sólida para geração de certificados em massa. Como o layout de cada certificado é único, para usar com o seu próprio modelo PDF você precisará ajustar algumas variáveis no arquivo `gerar_certificados.py`:

* **Posicionamento (Eixos X e Y):** Ajuste as variáveis `X0`, `X1` e `baseline1` para alinhar o texto com as coordenadas exatas do seu PDF.
* **Nomes das Colunas:** Na função `main()`, altere as chaves de busca (ex: `linha.get("Participante")`) para os nomes exatos das colunas da sua planilha Excel.
* **Corpo do Texto:** Na função `gerar_certificado`, altere a variável `texto_resto` para construir a frase do jeito que sua instituição exige.