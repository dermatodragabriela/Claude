# Custos da clínica por categoria

Lê as notas fiscais — **XML** (NF-e e NFC-e), **PDF** (DANFE) e **fotos**
(.jpg, .png, .webp) de notas e cupons —, classifica cada item
(café, papel, seringa, agulha...) e gera a planilha `relatorio_custos.xlsx`.

O XML é lido diretamente e é exato. PDF e foto são lidos pela IA do Claude
(veja **Notas em PDF ou foto** abaixo).

## Passo a passo (primeira vez)

1. Instale o Python: https://www.python.org/downloads/ (no Windows, marque
   **"Add Python to PATH"** na instalação).
2. Abra o Terminal (Windows: tecle Iniciar, digite `cmd`) e rode uma vez:
   ```
   pip install pandas openpyxl anthropic pillow
   ```
   (`anthropic` e `pillow` só são necessários para PDF e fotos.)
3. Baixe esta pasta `custos-clinica` para o seu computador.

## Uso no dia a dia

1. Salve as notas (XML, PDF ou foto) dentro da pasta `notas/` (pode organizar
   em subpastas, ex.: `notas/2026-11/`). O mês de cada nota vem da data de
   emissão, não da pasta. Prefira o XML quando tiver: é exato e gratuito.
   - O fornecedor envia o XML por e-mail junto com o PDF da nota.
   - Também dá para baixar no Portal da NF-e / com a contabilidade
     (eles conseguem exportar todas as notas emitidas para o CNPJ da clínica).
2. No Terminal, entre na pasta e rode:
   ```
   cd caminho/para/custos-clinica
   python custos.py
   ```
3. Abra `relatorio_custos.xlsx`. Abas:
   - **Total mensal** – valor global de cada mês e nº de notas
   - **Resumo por categoria** – total de cada categoria
   - **Valor por mês** – categoria x mês (R$)
   - **Unidades por mês** – quantas unidades de cada produto por mês
   - **Quantidades detalhadas** – por produto e mês: embalagens compradas,
     unidades totais e custo por unidade
   - **Por fornecedor**
   - **Todos os itens** – cada produto de cada nota
   - **Sem categoria** – itens que o programa não soube classificar
   - **Conferir leitura IA** – só aparece se houver PDF/foto; veja abaixo

Notas repetidas são contadas só uma vez — inclusive a mesma nota salva em XML
e em PDF (o programa reconhece pela chave de acesso e usa o XML).

## Notas de serviço (NFS-e)

O XML da NFS-e do padrão nacional (contabilidade, locação, manutenção...) é
lido direto, como o da NF-e. O item vai para a categoria pela descrição do
serviço (ex.: "contabilidade" → **Serviços**).

## Lançamentos manuais (notas sem XML)

Para uma nota que só existe em PDF ou papel, sem usar a IA paga, crie um
arquivo `.csv` dentro de `notas/` (ex.: `notas/lancamentos.csv`), uma linha
por item, separado por ponto e vírgula:

```
data;fornecedor;numero;descricao;quantidade;unidade;valor;chave;arquivo
13/07/2026;SINGULAR MEDICAMENTOS;257063;FAULDFLUOR 500MG C/5;1;CX;246,59;;NFE-257063.pdf
```

`chave` (chave de acesso) e `arquivo` (nome do PDF) são opcionais, mas
ajudam: com eles o programa sabe que aquele PDF já foi lançado e não tenta
lê-lo de novo. Você também pode pedir ao Claude, numa conversa, para ler os
PDFs e montar esse arquivo.

## Notas em PDF ou foto

PDF e fotos são enviados para a API do Claude (Anthropic), que lê a nota e
devolve fornecedor, data, itens e valores.

**Configurar uma vez:**

1. Crie uma conta em https://console.anthropic.com, adicione créditos e gere
   uma chave de API (**API Keys → Create Key**).
2. Guarde a chave como variável de ambiente `ANTHROPIC_API_KEY`:
   - Windows: Iniciar → digite "variáveis de ambiente" → **Editar as variáveis
     de ambiente do sistema** → **Variáveis de Ambiente** → em "Variáveis de
     usuário" clique **Novo**: nome `ANTHROPIC_API_KEY`, valor = a chave.
     Feche e abra o Terminal de novo.
   - Mac/Linux: `export ANTHROPIC_API_KEY=sua-chave` (ou no `~/.zshrc`).
   - Não coloque a chave em nenhum arquivo desta pasta.

**Custo:** cada PDF/foto custa alguns centavos (depende do tamanho da nota).
Cada arquivo é lido **uma vez só**: o resultado fica salvo na pasta
`lidas_pela_ia/`, e rodar o programa de novo não cobra outra vez. Se apagar
essa pasta, as notas serão lidas (e cobradas) de novo.

**Privacidade:** o conteúdo das notas de PDF/foto é enviado para a Anthropic.
Os XML não são enviados para lugar nenhum.

**Confira a leitura.** A IA é boa, mas pode errar, principalmente em fotos
tortas, borradas ou cupons apagados. A aba **Conferir leitura IA** mostra,
para cada PDF/foto, o total da nota, a soma dos itens lidos, a diferença e
qualquer observação da IA (ex.: "data ilegível"). Diferença diferente de zero
pode ser desconto/frete no total da nota ou um item lido errado — abra o
arquivo e confira. Itens sem data legível aparecem no mês **SEM DATA**.

Dicas para fotos: nota inteira na foto, sem sombra, reta e bem focada.
Fotos do iPhone em **.heic** não são lidas: mude a câmera para "Mais
compatível" (JPG) ou envie como JPG.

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

- Cupom em papel precisa ser fotografado ou escaneado.
- PDF/foto dependem da leitura da IA: confira a aba **Conferir leitura IA**.
- Valor do item (XML) = produto − desconto + frete/seguro/outros + IPI da nota.
- A pasta `notas/exemplos` tem duas notas fictícias só para teste — apague-as
  quando for usar com notas reais.
