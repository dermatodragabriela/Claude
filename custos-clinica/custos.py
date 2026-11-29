"""
Custos da clínica por categoria a partir de notas fiscais eletrônicas (XML).

Como usar:
  1. Coloque os arquivos .xml das notas na pasta "notas" (pode ter subpastas).
  2. Ajuste as categorias e palavras-chave em "categorias.csv" se quiser.
  3. Rode:  python custos.py
  4. Abra o arquivo "relatorio_custos.xlsx" que será criado.
"""
import csv
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd

PASTA = Path(__file__).resolve().parent
PASTA_NOTAS = PASTA / "notas"
ARQ_CATEGORIAS = PASTA / "categorias.csv"
ARQ_RELATORIO = PASTA / "relatorio_custos.xlsx"
NS = {"nfe": "http://www.portalfiscal.inf.br/nfe"}
SEM_CATEGORIA = "SEM CATEGORIA"


def normalizar(texto: str) -> str:
    """Minúsculas e sem acentos, para comparar 'Açúcar' com 'acucar'."""
    texto = unicodedata.normalize("NFKD", texto or "")
    return "".join(c for c in texto if not unicodedata.combining(c)).lower()


def carregar_categorias():
    regras = []
    with open(ARQ_CATEGORIAS, encoding="utf-8") as f:
        for linha in csv.DictReader(f, delimiter=";"):
            palavras = [normalizar(p).strip() for p in linha["palavras_chave"].split(",")]
            # cada palavra precisa estar no início de uma palavra da descrição
            # (ex.: "cha" pega "Chá Mate", mas "pano" não pega "campano")
            padroes = [re.compile(r"\b" + re.escape(p)) for p in palavras if p]
            regras.append((linha["categoria"].strip(), padroes))
    return regras


def classificar(descricao: str, regras) -> str:
    desc = normalizar(descricao)
    for categoria, padroes in regras:
        if any(p.search(desc) for p in padroes):
            return categoria
    return SEM_CATEGORIA


def num(elem, caminho) -> float:
    achado = elem.find(caminho, NS)
    return float(achado.text) if achado is not None and achado.text else 0.0


def texto(elem, caminho) -> str:
    achado = elem.find(caminho, NS)
    return achado.text.strip() if achado is not None and achado.text else ""


# "CX 100", "PCT C/10", "C/100", "CAIXA COM 50"... -> quantas unidades vêm na embalagem.
# Ignora medidas como "500ML", "1KG", "25X7".
MEDIDAS = r"(?!\s*(?:ml|g|mg|kg|l|lt|mm|cm|m|mcg|ui|%|x)\b)(?![\d,.x])"
EMBALAGEM = re.compile(
    r"\b(?:cx|caixa|pct|pc|pacote|emb|embalagem|fd|fardo|kit)\.?\s*(?:c/|com)?\s*(\d+)" + MEDIDAS
    + r"|\bc/\s*(\d+)" + MEDIDAS)


def unidades_por_embalagem(descricao: str) -> int:
    achado = EMBALAGEM.search(normalizar(descricao))
    return int(achado.group(1) or achado.group(2)) if achado else 1


def ler_nota(arquivo: Path, regras):
    raiz = ET.parse(arquivo).getroot()
    inf = raiz.find(".//nfe:infNFe", NS)
    if inf is None:
        raise ValueError("não parece ser um XML de NF-e/NFC-e")
    chave = inf.get("Id", "").replace("NFe", "") or arquivo.stem
    data = texto(inf, "nfe:ide/nfe:dhEmi") or texto(inf, "nfe:ide/nfe:dEmi")
    fornecedor = texto(inf, "nfe:emit/nfe:xFant") or texto(inf, "nfe:emit/nfe:xNome")
    numero = texto(inf, "nfe:ide/nfe:nNF")

    itens = []
    for det in inf.findall("nfe:det", NS):
        prod = det.find("nfe:prod", NS)
        descricao = texto(prod, "nfe:xProd")
        # valor efetivamente pago pelo item: produto - desconto + frete/seguro/outros + IPI
        valor = (num(prod, "nfe:vProd") - num(prod, "nfe:vDesc") + num(prod, "nfe:vFrete")
                 + num(prod, "nfe:vSeg") + num(prod, "nfe:vOutro")
                 + num(det, ".//nfe:IPI/nfe:IPITrib/nfe:vIPI"))
        itens.append({
            "Data": data[:10],
            "Fornecedor": fornecedor,
            "Nº nota": numero,
            "Produto": descricao,
            "Quantidade": num(prod, "nfe:qCom"),
            "Unidade": texto(prod, "nfe:uCom"),
            "Unid. por embalagem": unidades_por_embalagem(descricao),
            "Valor (R$)": round(valor, 2),
            "Categoria": classificar(descricao, regras),
            "Chave": chave,
            "Arquivo": arquivo.name,
        })
    return chave, itens


def main():
    regras = carregar_categorias()
    arquivos = sorted(PASTA_NOTAS.rglob("*.xml"))
    if not arquivos:
        print(f"Nenhum arquivo .xml encontrado em: {PASTA_NOTAS}")
        sys.exit(1)

    vistas, todos, problemas = set(), [], []
    for arq in arquivos:
        try:
            chave, itens = ler_nota(arq, regras)
        except Exception as erro:
            problemas.append(f"{arq.name}: {erro}")
            continue
        if chave in vistas:  # mesma nota salva duas vezes
            continue
        vistas.add(chave)
        todos.extend(itens)

    df = pd.DataFrame(todos)
    df["Data"] = pd.to_datetime(df["Data"], errors="coerce")
    df["Mês"] = df["Data"].dt.strftime("%Y-%m")
    df["Unidades totais"] = df["Quantidade"] * df["Unid. por embalagem"]

    # Valor global de cada mês
    total_mensal = df.groupby("Mês").agg(**{
        "Valor total (R$)": ("Valor (R$)", "sum"),
        "Nº de notas": ("Chave", "nunique"),
        "Nº de itens": ("Produto", "count"),
    }).reset_index()
    total_mensal["Variação vs mês anterior (%)"] = (
        total_mensal["Valor total (R$)"].pct_change() * 100).round(1)
    total_mensal = pd.concat([total_mensal, pd.DataFrame([{
        "Mês": "TOTAL GERAL",
        "Valor total (R$)": total_mensal["Valor total (R$)"].sum(),
        "Nº de notas": df["Chave"].nunique(),
        "Nº de itens": len(df),
    }])], ignore_index=True)

    # Quantidades por produto e mês
    chaves = ["Categoria", "Produto", "Unidade", "Unid. por embalagem"]
    quantidades = df.groupby(chaves + ["Mês"]).agg(**{
        "Qtd. comprada (embalagens)": ("Quantidade", "sum"),
        "Unidades totais": ("Unidades totais", "sum"),
        "Valor (R$)": ("Valor (R$)", "sum"),
    }).reset_index()
    quantidades["Custo por unidade (R$)"] = (
        quantidades["Valor (R$)"] / quantidades["Unidades totais"]).round(4)
    quantidades = quantidades.sort_values(["Mês", "Categoria", "Produto"])
    unidades_mes = df.pivot_table(index=["Categoria", "Produto"], columns="Mês",
                                  values="Unidades totais", aggfunc="sum", fill_value=0,
                                  margins=True, margins_name="TOTAL")

    resumo = (df.groupby("Categoria")["Valor (R$)"].sum().sort_values(ascending=False)
                .reset_index())
    resumo["% do total"] = (resumo["Valor (R$)"] / resumo["Valor (R$)"].sum() * 100).round(1)
    total = pd.DataFrame([{"Categoria": "TOTAL", "Valor (R$)": resumo["Valor (R$)"].sum(),
                           "% do total": 100.0}])
    resumo = pd.concat([resumo, total], ignore_index=True)

    por_mes = df.pivot_table(index="Categoria", columns="Mês", values="Valor (R$)",
                             aggfunc="sum", fill_value=0, margins=True, margins_name="TOTAL")
    por_fornecedor = (df.groupby(["Fornecedor", "Categoria"])["Valor (R$)"].sum()
                        .reset_index().sort_values("Valor (R$)", ascending=False))
    sem_cat = df[df["Categoria"] == SEM_CATEGORIA]

    with pd.ExcelWriter(ARQ_RELATORIO, engine="openpyxl") as xls:
        total_mensal.to_excel(xls, sheet_name="Total mensal", index=False)
        resumo.to_excel(xls, sheet_name="Resumo por categoria", index=False)
        por_mes.to_excel(xls, sheet_name="Valor por mês")
        unidades_mes.to_excel(xls, sheet_name="Unidades por mês")
        quantidades.to_excel(xls, sheet_name="Quantidades detalhadas", index=False)
        por_fornecedor.to_excel(xls, sheet_name="Por fornecedor", index=False)
        df.drop(columns="Mês").sort_values("Data").to_excel(xls, sheet_name="Todos os itens", index=False)
        sem_cat.drop(columns="Mês").to_excel(xls, sheet_name="Sem categoria", index=False)
        for aba in xls.sheets.values():
            for coluna in aba.columns:
                largura = max(len(str(c.value or "")) for c in coluna)
                aba.column_dimensions[coluna[0].column_letter].width = min(largura + 2, 60)
            for linha in aba.iter_rows():
                for c in linha:
                    if isinstance(c.value, float):
                        c.number_format = '#,##0.00' if c.value % 1 else '#,##0'

    print(f"Notas lidas: {len(vistas)}  |  Itens: {len(df)}\n")
    print("TOTAL MENSAL")
    print(total_mensal.drop(columns="Variação vs mês anterior (%)").to_string(index=False))
    print("\nPOR CATEGORIA")
    print(resumo.to_string(index=False))
    if len(sem_cat):
        print(f"\nATENÇÃO: {len(sem_cat)} item(ns) sem categoria. Veja a aba 'Sem categoria' "
              "e acrescente palavras-chave em categorias.csv.")
    for p in problemas:
        print("Não consegui ler:", p)
    print(f"\nRelatório salvo em: {ARQ_RELATORIO}")


if __name__ == "__main__":
    main()
