# Custos da clínica por categoria

Lê os arquivos **XML** das notas fiscais (NF-e e NFC-e), classifica cada item
(café, papel, seringa, agulha...) e gera a planilha `relatorio_custos.xlsx`.

## Passo a passo (primeira vez)

1. Instale o Python: https://www.python.org/downloads/ (no Windows, marque
   **"Add Python to PATH"** na instalação).
2. Abra o Terminal (Windows: tecle Iniciar, digite `cmd`) e rode uma vez:
   ```
   pip install pandas openpyxl
   ```
3. Baixe esta pasta `custos-clinica` para o seu computador.

## Uso no dia a dia

1. Salve os **XML** das notas dentro da pasta `notas/` (pode organizar em
   subpastas, ex.: `notas/2026-11/`).
   - O fornecedor envia o XML por e-mail junto com o PDF da nota.
   - Também dá para baixar no Portal da NF-e / com a contabilidade
     (eles conseguem exportar todas as notas emitidas para o CNPJ da clínica).
2. No Terminal, entre na pasta e rode:
   ```
   cd caminho/para/custos-clinica
   python custos.py
   ```
3. Abra `relatorio_custos.xlsx`. Abas:
   - **Total mensal** – valor global de cada mês, nº de notas e variação
     em relação ao mês anterior
   - **Resumo por categoria** – total e % de cada categoria
   - **Valor por mês** – categoria x mês (R$)
   - **Unidades por mês** – quantas unidades de cada produto por mês
   - **Quantidades detalhadas** – por produto e mês: embalagens compradas,
     unidades totais e custo por unidade
   - **Por fornecedor**
   - **Todos os itens** – cada produto de cada nota
   - **Sem categoria** – itens que o programa não soube classificar

Notas repetidas (mesmo arquivo salvo duas vezes) são contadas só uma vez.

## Ajustando as categorias

Abra `categorias.csv` no Excel ou Bloco de Notas. Cada linha é
`categoria;palavras, separadas, por, vírgula`. Se um item aparecer em
**Sem categoria**, acrescente uma palavra da descrição dele na categoria certa
(ou crie uma nova linha). Acentos e maiúsculas não importam.

A **ordem das linhas importa**: o item vai para a primeira categoria que
combinar. Ex.: "SERINGA 5ML S/ AGULHA" cai em *Seringas* porque essa linha vem
antes de *Agulhas*.

## Como as unidades são contadas

O programa olha a descrição do produto para saber quantas unidades vêm em
cada embalagem: "SERINGA 5ML **CX 100**" comprada 3 vezes = **300 seringas**.
Reconhece formatos como `CX 100`, `PCT 10`, `C/100`, `CAIXA COM 50`. Se a
descrição não disser, conta 1 por embalagem — confira a coluna
**Unid. por embalagem** na aba *Quantidades detalhadas*.

Importante: os números são de **compras** (o que entrou pelas notas), não do
consumo real. Se houver estoque parado, o uso do mês pode ser diferente.

## Limitações

- Precisa do **XML**. PDF/foto da nota (DANFE) ou cupom em papel não são lidos.
- Valor do item = produto − desconto + frete/seguro/outros + IPI da nota.
- A pasta `notas/exemplos` tem duas notas fictícias só para teste — apague-as
  quando for usar com notas reais.
