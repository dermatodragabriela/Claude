"""
Leitura de notas em PDF (DANFE) e em foto/imagem usando a API do Claude.

O arquivo é enviado para a Anthropic, que devolve os dados da nota já
organizados (fornecedor, data, itens e valores). O resultado de cada arquivo
fica guardado na pasta "lidas_pela_ia", então rodar o programa de novo não
cobra de novo pela mesma nota.

Precisa da variável de ambiente ANTHROPIC_API_KEY (veja o README).
"""
import base64
import hashlib
import io
import json
import os
from pathlib import Path

MODELO = "claude-opus-5-5"
EXTENSOES_PDF = {".pdf"}
EXTENSOES_IMAGEM = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
                    ".webp": "image/webp"}
EXTENSOES = EXTENSOES_PDF | set(EXTENSOES_IMAGEM)
LIMITE_IMAGEM = 5 * 1024 * 1024  # a API aceita imagens de até 5 MB

ESQUEMA = {
    "type": "object",
    "properties": {
        "e_nota_fiscal": {
            "type": "boolean",
            "description": "true se o arquivo é uma nota fiscal, DANFE ou cupom de compra legível",
        },
        "fornecedor": {"type": "string", "description": "nome fantasia ou razão social do emitente"},
        "numero": {"type": "string", "description": "número da nota ou do cupom; vazio se não houver"},
        "data_emissao": {"type": "string", "description": "data de emissão no formato AAAA-MM-DD"},
        "chave_acesso": {
            "type": "string",
            "description": "chave de acesso de 44 dígitos, só os números; vazio se não aparecer",
        },
        "valor_total_nota": {"type": "number", "description": "valor total pago pela nota, em reais"},
        "itens": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "descricao": {"type": "string", "description": "descrição do produto como está na nota"},
                    "quantidade": {"type": "number"},
                    "unidade": {"type": "string", "description": "UN, CX, PCT, KG... vazio se não houver"},
                    "valor_total": {
                        "type": "number",
                        "description": "valor total da linha em reais, já com o desconto do item",
                    },
                },
                "required": ["descricao", "quantidade", "unidade", "valor_total"],
                "additionalProperties": False,
            },
        },
        "observacao": {
            "type": "string",
            "description": "trechos ilegíveis ou dúvidas sobre a leitura; vazio se tudo estiver claro",
        },
    },
    "required": ["e_nota_fiscal", "fornecedor", "numero", "data_emissao", "chave_acesso",
                 "valor_total_nota", "itens", "observacao"],
    "additionalProperties": False,
}

INSTRUCAO = """Este arquivo é uma nota fiscal brasileira de compra de uma clínica \
(DANFE de NF-e, NFC-e, cupom fiscal ou nota de serviço), em PDF ou foto.

Extraia os dados exatamente como aparecem no documento:
- Um item por linha de produto. Copie a descrição como está escrita, sem corrigir nem abreviar.
- Valores em reais como número (1.234,56 vira 1234.56).
- valor_total de cada item é o total da linha, já descontado o desconto do próprio item, se houver.
- Se algum número estiver ilegível, use a melhor leitura possível e explique em "observacao".
- Não invente itens nem valores que não estejam no documento.
- Se o arquivo não for uma nota ou cupom de compra, responda com e_nota_fiscal = false e itens vazio."""


class ErroLeitura(Exception):
    pass


def _bloco_do_arquivo(arquivo: Path) -> dict:
    extensao = arquivo.suffix.lower()
    dados = arquivo.read_bytes()
    if extensao in EXTENSOES_PDF:
        return {"type": "document", "source": {
            "type": "base64", "media_type": "application/pdf",
            "data": base64.standard_b64encode(dados).decode("ascii")}}

    tipo = EXTENSOES_IMAGEM[extensao]
    if len(dados) > LIMITE_IMAGEM:
        dados, tipo = _reduzir_imagem(dados)
    return {"type": "image", "source": {
        "type": "base64", "media_type": tipo,
        "data": base64.standard_b64encode(dados).decode("ascii")}}


def _reduzir_imagem(dados: bytes):
    """Fotos de celular costumam passar de 5 MB: reduz e salva como JPEG."""
    try:
        from PIL import Image
    except ImportError:
        raise ErroLeitura("foto maior que 5 MB; instale o Pillow (pip install pillow) "
                          "ou reduza a foto antes")
    imagem = Image.open(io.BytesIO(dados)).convert("RGB")
    imagem.thumbnail((2400, 2400))
    for qualidade in (90, 80, 70, 60):
        saida = io.BytesIO()
        imagem.save(saida, format="JPEG", quality=qualidade)
        if saida.tell() <= LIMITE_IMAGEM:
            return saida.getvalue(), "image/jpeg"
    raise ErroLeitura("não consegui reduzir a foto para menos de 5 MB")


def _perguntar_ao_claude(cliente, arquivo: Path) -> dict:
    import anthropic

    try:
        resposta = cliente.beta.messages.create(
            model=MODELO,
            max_tokens=16000,
            # se o modelo principal recusar, a própria API tenta outro modelo
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            output_config={"format": {"type": "json_schema", "schema": ESQUEMA}},
            messages=[{"role": "user", "content": [
                _bloco_do_arquivo(arquivo),
                {"type": "text", "text": INSTRUCAO},
            ]}],
        )
    except anthropic.AuthenticationError:
        raise ErroLeitura("chave da API inválida (confira ANTHROPIC_API_KEY)")
    except anthropic.PermissionDeniedError:
        raise ErroLeitura("a chave da API não tem permissão (confira créditos e acesso no Console)")
    except anthropic.RateLimitError:
        raise ErroLeitura("limite de uso da API atingido; espere alguns minutos e rode de novo")
    except anthropic.BadRequestError as erro:
        raise ErroLeitura(f"a API recusou o arquivo: {erro.message}")
    except anthropic.APIStatusError as erro:
        raise ErroLeitura(f"erro da API ({erro.status_code}); tente de novo mais tarde")
    except anthropic.APIConnectionError:
        raise ErroLeitura("sem conexão com a internet")

    if resposta.stop_reason == "refusal":
        raise ErroLeitura("a IA não quis ler este arquivo")
    if resposta.stop_reason == "max_tokens":
        raise ErroLeitura("nota grande demais para ler de uma vez")
    texto = next((b.text for b in resposta.content if b.type == "text"), None)
    if not texto:
        raise ErroLeitura("a IA não devolveu os dados")
    return json.loads(texto)


def ler_arquivo(arquivo: Path, pasta_cache: Path, cliente) -> dict:
    """Devolve os dados da nota, usando o resultado guardado se já foi lida antes."""
    resumo = hashlib.sha256(arquivo.read_bytes()).hexdigest()
    guardado = pasta_cache / f"{resumo}.json"
    if guardado.exists():
        return json.loads(guardado.read_text(encoding="utf-8"))

    if cliente is None:
        raise ErroLeitura("PDF/foto precisa da chave da API do Claude (ANTHROPIC_API_KEY); "
                          "veja o README")
    print(f"Lendo com IA: {arquivo.name} ...")
    dados = _perguntar_ao_claude(cliente, arquivo)
    dados["hash"] = resumo
    pasta_cache.mkdir(exist_ok=True)
    guardado.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
    return dados


def criar_cliente():
    """Cliente da API, ou None se não houver chave configurada."""
    if not (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")):
        return None
    try:
        import anthropic
    except ImportError:
        raise SystemExit("Para ler PDF/foto instale a biblioteca:  pip install anthropic")
    return anthropic.Anthropic()
