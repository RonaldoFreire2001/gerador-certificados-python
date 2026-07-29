"""
GERADOR DE CERTIFICADOS - AUTOMAÇÃO EM PYTHON
Projeto de Portfólio (Dados Fictícios)
"""

import fitz
import pandas as pd
import os

TEMPLATE_PDF = "modelo_certificado.pdf"
PLANILHA     = "dados_exemplo.xlsx" # Aponta para os dados falsos
PASTA_SAIDA  = "certificados_gerados"

X0   = 88.9
X1   = 750.0
COR  = (0.329, 0.322, 0.322)
TAM  = 18

def gerar_certificado(nome, qualificacao, duracao, data, local, caminho_saida):
    doc  = fitz.open(TEMPLATE_PDF)
    page = doc[0]

    # 1. Apaga os marcadores do PDF
    marcadores = [
        "NOME_AQUI", "QUALIFICACAO_AQUI", "DURACAO_AQUI", "DATA_AQUI", "LOCAL_AQUI",
        "participou e concluiu", "realizada no dia", "carga horária total",
    ]
    for bloco in page.get_text("dict")["blocks"]:
        if bloco.get("type") != 0:
            continue
        for linha in bloco["lines"]:
            for span in linha["spans"]:
                if any(m in span["text"] for m in marcadores):
                    page.add_redact_annot(fitz.Rect(span["bbox"]), fill=(1, 1, 1))
    page.apply_redactions()

    # 2. Escreve o Nome
    baseline1 = 269.5 + TAM 
    font_bold = fitz.Font("hebo")
    larg_nome = font_bold.text_length(nome, fontsize=TAM)

    page.insert_text((X0, baseline1), nome, fontsize=TAM, color=COR, fontname="hebo")
    sufixo = " participou e concluiu a qualificação em"
    page.insert_text((X0 + larg_nome, baseline1), sufixo, fontsize=TAM, color=COR, fontname="helv")

    # 3. Escreve o restante do texto
    texto_resto = (
        f'"{qualificacao}", com carga horária total de '
        f'{duracao}, realizada no dia {data}, na cidade de '
        f'{local}.'
    )
    rect_resto = fitz.Rect(X0, 294.2, X1, 390)
    page.insert_textbox(rect_resto, texto_resto, fontsize=TAM, color=COR, fontname="helv", align=0)

    doc.save(caminho_saida)
    doc.close()

def main():
    if not os.path.exists(TEMPLATE_PDF):
        print(f"❌ Modelo não encontrado: '{TEMPLATE_PDF}'"); return
    if not os.path.exists(PLANILHA):
        print(f"❌ Planilha não encontrada: '{PLANILHA}'"); return

    print(f"📄 Lendo planilha fictícia '{PLANILHA}'...")
    df = pd.read_excel(PLANILHA, dtype=str)
    df.columns = df.columns.str.strip()
    df = df.fillna("")

    os.makedirs(PASTA_SAIDA, exist_ok=True)
    erros = 0
    gerados = 0

    for i, (_, linha) in enumerate(df.iterrows(), 1):
        # VOLTEI PARA OS NOMES ORIGINAIS DAS COLUNAS AQUI!
        nome = linha.get("Participante", "").strip()
        if not nome: continue

        qualificacao = linha.get("Qualificação / Atividade", "").strip()
        duracao      = linha.get("Carga Horária", "").strip()
        local        = linha.get("Local", "").strip()
        
        # Tratamento da data que tinha no seu código original
        data = linha.get("Data", "").strip().replace(" 00:00:00", "")
        if "-" in data and len(data) == 10:
            ano, mes, dia = data.split("-")
            data = f"{dia}/{mes}/{ano}"

        if not all([qualificacao, duracao, data, local]):
            print(f"  ⚠️  [{i}] '{nome}' com dados incompletos — pulando.")
            erros += 1
            continue

        nome_arq = "".join(c for c in nome if c.isalnum() or c in " _-").strip().replace(" ", "_")
        saida    = os.path.join(PASTA_SAIDA, f"certificado_EXEMPLO_{nome_arq}_{i}.pdf")

        if os.path.exists(saida):
            print(f"  ⏭️  [{i}] {nome} — já existe, pulando.")
            continue

        try:
            gerar_certificado(nome, qualificacao, duracao, data, local, saida)
            print(f"  ✅ [{i}] {nome}")
            gerados += 1
        except Exception as e:
            print(f"  ❌ [{i}] Erro em '{nome}': {e}")
            erros += 1

    print(f"\n✅ Concluído! {gerados} certificados gerados na pasta '{PASTA_SAIDA}/'")

if __name__ == "__main__":
    main()