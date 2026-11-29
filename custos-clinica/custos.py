"""
Custos da clínica por categoria a partir das notas fiscais.

Lê XML de NF-e/NFC-e diretamente. PDF (DANFE) e fotos de notas/cupons são
lidos pela IA do Claude (precisa da chave da API; veja leitor_ia.py e o README).

Como usar:
  1. Coloque as notas (.xml, .pdf, .jpg, .png) na pasta "notas" (pode ter subpastas).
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

import leitor_ia

PASTA = Path(__file__).resolve().parent
PASTA_NOTAS = PASTA / "notas"
PASTA_CACHE_IA = PASTA / "lidas_pela_ia"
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
            "Origem": "XML",
            "Chave": chave,
            "Arquivo": arquivo.name,
        })
    return chave, itens


NS_NFSE = {"s": "http://www.sped.fazenda.gov.br/nfse"}


def ler_nfse(arquivo: Path, regras):
    """NFS-e do padrão nacional (nota de serviço: contabilidade, locação...)."""
    raiz = ET.parse(arquivo).getroot()
    inf = raiz.find(".//s:infNFSe", NS_NFSE)
    if inf is None:
        raise ValueError("não parece ser um XML de NF-e, NFC-e ou NFS-e nacional")

    def t(caminho):
        achado = inf.find(caminho, NS_NFSE)
        return achado.text.strip() if achado is not None and achado.text else ""

    chave = re.sub(r"\D", "", inf.get("Id", "")) or arquivo.stem
    descricao = t(".//s:serv/s:cServ/s:xDescServ") or t("s:xTribNac") or "Serviço"
    valor = float(t(".//s:vServPrest/s:vServ") or t("s:valores/s:vLiq") or 0)
    return chave, [{
        "Data": (t(".//s:infDPS/s:dhEmi") or t("s:dhProc"))[:10],
        "Fornecedor": t("s:emit/s:xFant") or t("s:emit/s:xNome"),
        "Nº nota": t("s:nNFSe"),
        "Produto": descricao,
        "Quantidade": 1.0,
        "Unidade": "SERV",
        "Unid. por embalagem": 1,
        "Valor (R$)": round(valor, 2),
        "Categoria": classificar(descricao + " " + t("s:xTribNac"), regras),
        "Origem": "XML NFS-e",
        "Chave": chave,
        "Arquivo": arquivo.name,
    }]


def ler_xml(arquivo: Path, regras):
    raiz = ET.parse(arquivo).getroot()
    if raiz.find(".//s:infNFSe", NS_NFSE) is not None or raiz.tag.endswith("}NFSe"):
        return ler_nfse(arquivo, regras)
    return ler_nota(arquivo, regras)


def ler_lancamentos(arquivo: Path, regras):
    """
    Notas digitadas à mão (ou lidas pelo Claude numa conversa), uma linha por item:
    data;fornecedor;numero;descricao;quantidade;unidade;valor;chave;arquivo
    A data pode ser 2026-07-13 ou 13/07/2026; valores com vírgula ou ponto.
    """
    def numero(v):
        v = (v or "").strip().replace("R$", "").strip()
        if "," in v:
            v = v.replace(".", "").replace(",", ".")
        return float(v or 0)

    def data_iso(v):
        v = (v or "").strip()
        achado = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", v)
        return f"{achado[3]}-{int(achado[2]):02d}-{int(achado[1]):02d}" if achado else v[:10]

    notas = {}
    with open(arquivo, encoding="utf-8-sig") as f:
        for n, linha in enumerate(csv.DictReader(f, delimiter=";"), start=2):
            if not any((v or "").strip() for v in linha.values()):
                continue
            linha = {k.strip().lower(): (v or "").strip() for k, v in linha.items() if k}
            descricao = linha.get("descricao", "")
            # sem chave de acesso, a nota é identificada por fornecedor + número
            chave = re.sub(r"\D", "", linha.get("chave", "")) or \
                f"manual:{normalizar(linha.get('fornecedor', ''))}:{linha.get('numero', '')}"
            notas.setdefault(chave, []).append({
                "Data": data_iso(linha.get("data")),
                "Fornecedor": linha.get("fornecedor", ""),
                "Nº nota": linha.get("numero", ""),
                "Produto": descricao,
                "Quantidade": numero(linha.get("quantidade") or "1"),
                "Unidade": linha.get("unidade", ""),
                "Unid. por embalagem": unidades_por_embalagem(descricao),
                "Valor (R$)": round(numero(linha.get("valor")), 2),
                "Categoria": classificar(descricao, regras),
                "Origem": "Lançamento manual",
                "Chave": chave,
                "Arquivo": linha.get("arquivo") or f"{arquivo.name} (linha {n})",
            })
    return list(notas.items())


def ler_nota_ia(arquivo: Path, regras, cliente):
    """PDF ou foto: a IA extrai os dados; aqui viram as mesmas linhas do XML."""
    dados = leitor_ia.ler_arquivo(arquivo, PASTA_CACHE_IA, cliente)
    if not dados.get("e_nota_fiscal"):
        raise ValueError("a IA não reconheceu uma nota fiscal neste arquivo")
    chave_acesso = re.sub(r"\D", "", dados.get("chave_acesso") or "")
    # a chave de acesso permite reconhecer a mesma nota salva em XML e em PDF
    chave = chave_acesso if len(chave_acesso) == 44 else dados["hash"]
    origem = "PDF (IA)" if arquivo.suffix.lower() == ".pdf" else "Foto (IA)"

    itens = []
    for item in dados["itens"]:
        itens.append({
            "Data": (dados.get("data_emissao") or "")[:10],
            "Fornecedor": dados.get("fornecedor", ""),
            "Nº nota": dados.get("numero", ""),
            "Produto": item["descricao"],
            "Quantidade": item["quantidade"],
            "Unidade": item["unidade"],
            "Unid. por embalagem": unidades_por_embalagem(item["descricao"]),
            "Valor (R$)": round(item["valor_total"], 2),
            "Categoria": classificar(item["descricao"], regras),
            "Origem": origem,
            "Chave": chave,
            "Arquivo": arquivo.name,
        })

    soma = round(sum(i["Valor (R$)"] for i in itens), 2)
    total_nota = round(dados.get("valor_total_nota") or 0, 2)
    conferencia = {
        "Arquivo": arquivo.name,
        "Origem": origem,
        "Fornecedor": dados.get("fornecedor", ""),
        "Nº nota": dados.get("numero", ""),
        "Data": (dados.get("data_emissao") or "")[:10],
        "Total da nota (R$)": total_nota,
        "Soma dos itens (R$)": soma,
        "Diferença (R$)": round(total_nota - soma, 2),
        "Observação da IA": dados.get("observacao", ""),
    }
    return chave, itens, conferencia


MESES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
ARQ_TABELA_MENSAL = PASTA / "tabela_custos_mensal.xlsx"


def nome_mes(mes: str) -> str:
    """'2026-07' -> 'Jul/2026'."""
    if not re.fullmatch(r"\d{4}-\d{2}", mes):
        return mes
    return f"{MESES[int(mes[5:]) - 1]}/{mes[:4]}"


def gerar_tabela_mensal(df: pd.DataFrame, destino: Path):
    """Planilha enxuta e formatada: custos por categoria x mês, e o detalhe de cada mês."""
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    moeda = '"R$" #,##0.00'
    negrito = Font(bold=True)
    titulo = Font(bold=True, size=14)
    cabecalho_fill = PatternFill("solid", fgColor="1F4E78")
    cabecalho_font = Font(bold=True, color="FFFFFF")
    total_fill = PatternFill("solid", fgColor="D9E1F2")
    mes_fill = PatternFill("solid", fgColor="BDD7EE")
    linha = Side(style="thin", color="BFBFBF")
    borda = Border(top=linha, bottom=linha, left=linha, right=linha)

    def cabecalho(aba, n_linha, valores):
        for c, v in enumerate(valores, start=1):
            cel = aba.cell(n_linha, c, v)
            cel.fill, cel.font, cel.border = cabecalho_fill, cabecalho_font, borda
            cel.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    meses = sorted(df["Mês"].unique(), key=lambda m: (m == "SEM DATA", m))
    wb = Workbook()

    # --- Aba 1: categoria x mês ---
    aba = wb.active
    aba.title = "Custos por mês"
    aba["A1"] = "Custos da clínica por mês"
    aba["A1"].font = titulo
    aba["A2"] = f"{nome_mes(meses[0])} a {nome_mes(meses[-1])}  ·  {df['Chave'].nunique()} notas"
    cabecalho(aba, 4, ["Categoria"] + [nome_mes(m) for m in meses] + ["Total", "% do total"])

    tabela = df.pivot_table(index="Categoria", columns="Mês", values="Valor (R$)",
                            aggfunc="sum", fill_value=0).reindex(columns=meses, fill_value=0)
    tabela["Total"] = tabela.sum(axis=1)
    tabela = tabela.sort_values("Total", ascending=False)
    total_geral = tabela["Total"].sum()

    n = 5
    for categoria, valores in tabela.iterrows():
        aba.cell(n, 1, categoria).border = borda
        for c, v in enumerate(list(valores), start=2):
            cel = aba.cell(n, c, round(v, 2) if v else None)
            cel.number_format, cel.border = moeda, borda
        cel = aba.cell(n, len(meses) + 3, valores["Total"] / total_geral if total_geral else 0)
        cel.number_format, cel.border = "0.0%", borda
        aba.cell(n, len(meses) + 2).font = negrito
        n += 1

    linhas_total = [("Total do mês", [tabela[m].sum() for m in meses] + [total_geral], moeda),
                    ("Nº de notas", [df.loc[df["Mês"] == m, "Chave"].nunique() for m in meses]
                     + [df["Chave"].nunique()], "0")]
    for rotulo, valores, formato in linhas_total:
        aba.cell(n, 1, rotulo)
        for c, v in enumerate(valores, start=2):
            aba.cell(n, c, round(v, 2) if formato == moeda else v).number_format = formato
        for c in range(1, len(meses) + 4):
            cel = aba.cell(n, c)
            cel.font, cel.fill, cel.border = negrito, total_fill, borda
        n += 1

    aba.column_dimensions["A"].width = 30
    for c in range(2, len(meses) + 4):
        aba.column_dimensions[get_column_letter(c)].width = 14
    aba.freeze_panes = "B5"

    # --- Aba 2: itens de cada mês, com subtotal ---
    det = wb.create_sheet("Detalhe por mês")
    det["A1"] = "Itens comprados em cada mês"
    det["A1"].font = titulo
    colunas = ["Data", "Fornecedor", "Nº nota", "Produto", "Categoria", "Qtd.", "Unid.", "Valor"]
    n = 3
    for m in meses:
        do_mes = df[df["Mês"] == m].sort_values(["Data", "Fornecedor", "Nº nota"])
        cel = det.cell(n, 1, f"{nome_mes(m)}  —  {do_mes['Chave'].nunique()} nota(s)")
        for c in range(1, len(colunas) + 1):
            det.cell(n, c).fill = mes_fill
            det.cell(n, c).font = Font(bold=True, size=12)
        n += 1
        cabecalho(det, n, colunas)
        n += 1
        for _, item in do_mes.iterrows():
            data = item["Data"].strftime("%d/%m/%Y") if pd.notna(item["Data"]) else ""
            valores = [data, item["Fornecedor"], item["Nº nota"], item["Produto"],
                       item["Categoria"], item["Quantidade"], item["Unidade"], item["Valor (R$)"]]
            for c, v in enumerate(valores, start=1):
                cel = det.cell(n, c, v)
                cel.border = borda
            det.cell(n, 6).number_format = "#,##0.##"
            det.cell(n, 8).number_format = moeda
            n += 1
        det.cell(n, 7, "Total")
        det.cell(n, 8, round(do_mes["Valor (R$)"].sum(), 2)).number_format = moeda
        for c in (7, 8):
            det.cell(n, c).font, det.cell(n, c).fill, det.cell(n, c).border = negrito, total_fill, borda
        n += 2
    for c, largura in enumerate([12, 30, 10, 60, 26, 8, 8, 14], start=1):
        det.column_dimensions[get_column_letter(c)].width = largura

    for planilha in (aba, det):
        planilha.page_setup.orientation = "landscape"
        planilha.page_setup.fitToWidth = 1
        planilha.page_setup.fitToHeight = 0
        planilha.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(destino)


def main():
    regras = carregar_categorias()
    todos_arquivos = [a for a in PASTA_NOTAS.rglob("*") if a.is_file()]
    # Ordem de prioridade quando a mesma nota aparece em mais de um arquivo:
    # XML (exato) > lançamento manual (.csv) > PDF/foto lidos pela IA.
    xmls = sorted(a for a in todos_arquivos if a.suffix.lower() == ".xml")
    csvs = sorted(a for a in todos_arquivos if a.suffix.lower() == ".csv")
    pdfs_e_fotos = sorted(a for a in todos_arquivos if a.suffix.lower() in leitor_ia.EXTENSOES)
    ignorados = sorted(a for a in todos_arquivos
                       if a.suffix.lower() not in leitor_ia.EXTENSOES | {".xml", ".csv"}
                       and not a.name.startswith("."))
    if not xmls and not csvs and not pdfs_e_fotos:
        print(f"Nenhuma nota (.xml, .csv, .pdf, .jpg, .png) encontrada em: {PASTA_NOTAS}")
        sys.exit(1)

    vistas, todos, problemas, conferencias = set(), [], [], []
    pdfs_ja_lancados = []

    def incluir(chave, itens, conferencia=None):
        if chave in vistas:  # mesma nota salva duas vezes
            return False
        vistas.add(chave)
        todos.extend(itens)
        if conferencia:
            conferencias.append(conferencia)
        return True

    for arq in xmls:
        try:
            incluir(*ler_xml(arq, regras))
        except Exception as erro:
            problemas.append(f"{arq.relative_to(PASTA_NOTAS)}: {erro}")
    for arq in csvs:
        try:
            for chave, itens in ler_lancamentos(arq, regras):
                incluir(chave, itens)
        except Exception as erro:
            problemas.append(f"{arq.relative_to(PASTA_NOTAS)}: {erro}")

    # PDF/foto cuja nota já entrou por XML ou lançamento (pela chave no nome do
    # arquivo) não precisa ser lido pela IA
    # (ex.: "nota.xml" e "nota.pdf" com o mesmo nome também contam como a mesma nota)
    nomes_lancados = {i["Arquivo"] for i in todos} | {Path(i["Arquivo"]).stem for i in todos}
    pendentes = []
    for arq in pdfs_e_fotos:
        digitos = re.findall(r"\d{44,}", arq.stem)
        if (arq.name in nomes_lancados or arq.stem in nomes_lancados
                or (digitos and digitos[0] in vistas)):
            pdfs_ja_lancados.append(arq)
        else:
            pendentes.append(arq)

    cliente = leitor_ia.criar_cliente() if pendentes else None
    for arq in pendentes:
        try:
            incluir(*ler_nota_ia(arq, regras, cliente))
        except Exception as erro:
            problemas.append(f"{arq.relative_to(PASTA_NOTAS)}: {erro}")

    if not todos:
        for p in problemas:
            print("Não consegui ler:", p)
        print("Nenhuma nota pôde ser lida.")
        sys.exit(1)

    df = pd.DataFrame(todos)
    df["Data"] = pd.to_datetime(df["Data"], errors="coerce")
    # sem data legível o item não pode sumir dos totais: vai para "SEM DATA"
    df["Mês"] = df["Data"].dt.strftime("%Y-%m").fillna("SEM DATA")
    df["Unidades totais"] = df["Quantidade"] * df["Unid. por embalagem"]

    # Valor global de cada mês
    total_mensal = df.groupby("Mês").agg(**{
        "Valor total (R$)": ("Valor (R$)", "sum"),
        "Nº de notas": ("Chave", "nunique"),
        "Nº de itens": ("Produto", "count"),
    }).reset_index()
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
    total = pd.DataFrame([{"Categoria": "TOTAL", "Valor (R$)": resumo["Valor (R$)"].sum()}])
    resumo = pd.concat([resumo, total], ignore_index=True)

    por_mes = df.pivot_table(index="Categoria", columns="Mês", values="Valor (R$)",
                             aggfunc="sum", fill_value=0, margins=True, margins_name="TOTAL")
    por_fornecedor = (df.groupby(["Fornecedor", "Categoria"])["Valor (R$)"].sum()
                        .reset_index().sort_values("Valor (R$)", ascending=False))
    sem_cat = df[df["Categoria"] == SEM_CATEGORIA]

    # Uma linha por nota, agrupadas por mês
    notas = (df.groupby(["Mês", "Data", "Fornecedor", "Nº nota", "Chave", "Origem"], dropna=False)
               .agg(**{"Valor (R$)": ("Valor (R$)", "sum"), "Nº de itens": ("Produto", "count"),
                       "Arquivo": ("Arquivo", "first")})
               .reset_index().sort_values(["Mês", "Data"]).drop(columns="Chave"))
    notas["Data"] = notas["Data"].dt.strftime("%d/%m/%Y")

    with pd.ExcelWriter(ARQ_RELATORIO, engine="openpyxl") as xls:
        total_mensal.to_excel(xls, sheet_name="Total mensal", index=False)
        notas.to_excel(xls, sheet_name="Notas por mês", index=False)
        resumo.to_excel(xls, sheet_name="Resumo por categoria", index=False)
        por_mes.to_excel(xls, sheet_name="Valor por mês")
        unidades_mes.to_excel(xls, sheet_name="Unidades por mês")
        quantidades.to_excel(xls, sheet_name="Quantidades detalhadas", index=False)
        por_fornecedor.to_excel(xls, sheet_name="Por fornecedor", index=False)
        df.drop(columns="Mês").sort_values("Data").to_excel(xls, sheet_name="Todos os itens", index=False)
        sem_cat.drop(columns="Mês").to_excel(xls, sheet_name="Sem categoria", index=False)
        if conferencias:
            pd.DataFrame(conferencias).to_excel(xls, sheet_name="Conferir leitura IA", index=False)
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
    print(total_mensal.to_string(index=False))
    print("\nPOR CATEGORIA")
    print(resumo.to_string(index=False))
    if len(sem_cat):
        print(f"\nATENÇÃO: {len(sem_cat)} item(ns) sem categoria. Veja a aba 'Sem categoria' "
              "e acrescente palavras-chave em categorias.csv.")
    if conferencias:
        divergentes = [c for c in conferencias if abs(c["Diferença (R$)"]) > 0.05
                       or c["Observação da IA"]]
        print(f"\n{len(conferencias)} nota(s) lida(s) pela IA (PDF/foto). Confira a aba "
              "'Conferir leitura IA'" + (f" — {len(divergentes)} com diferença ou observação."
                                         if divergentes else "."))
    if pdfs_ja_lancados:
        print(f"\n{len(pdfs_ja_lancados)} PDF/foto não precisaram ser lidos: a mesma nota já "
              "entrou pelo XML ou pelo lançamento manual.")
    for p in problemas:
        print("Não consegui ler:", p)
    for a in ignorados:
        print("Ignorado (formato não lido):", a.relative_to(PASTA_NOTAS))
    gerar_tabela_mensal(df, ARQ_TABELA_MENSAL)
    print(f"\nRelatório salvo em: {ARQ_RELATORIO}")
    print(f"Tabela de custos por mês: {ARQ_TABELA_MENSAL}")


if __name__ == "__main__":
    main()
