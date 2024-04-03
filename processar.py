"""Classifica um texto e extrai datas e valores em meticais."""

import re

TIPOS = {
    "fatura": ("fatura", "factura", "nuit", "iva"),
    "recibo": ("recibo", "recebemos"),
    "contrato": ("contrato", "clausula", "partes"),
    "identificacao": ("bilhete de identidade", "data de nascimento", "nacionalidade"),
}

DATA = re.compile(r"\b(\d{2})/(\d{2})/(\d{4})\b")
VALOR = re.compile(r"(\d{1,3}(?:[ .]\d{3})*(?:,\d{2})?)\s*(?:MT|MZN)\b", re.IGNORECASE)


def classificar(texto):
    baixo = texto.lower()
    pontos = {tipo: sum(1 for palavra in palavras if palavra in baixo) for tipo, palavras in TIPOS.items()}
    melhor = max(pontos, key=pontos.get)
    if pontos[melhor] == 0:
        return "desconhecido"
    return melhor


def extrair_datas(texto):
    encontradas = []
    for dia, mes, ano in DATA.findall(texto):
        if 1 <= int(dia) <= 31 and 1 <= int(mes) <= 12:
            encontradas.append(f"{dia}/{mes}/{ano}")
    return encontradas


def extrair_valores(texto):
    valores = []
    for bruto in VALOR.findall(texto):
        limpo = bruto.replace(" ", "").replace(".", "").replace(",", ".")
        valores.append(float(limpo))
    return valores


def processar(texto):
    return {
        "tipo": classificar(texto),
        "datas": extrair_datas(texto),
        "valores": extrair_valores(texto),
    }


if __name__ == "__main__":
    import sys
    from pathlib import Path

    origem = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    conteudo = origem.read_text(encoding="utf-8") if origem else sys.stdin.read()
    resultado = processar(conteudo)
    print(f"Tipo: {resultado['tipo']}")
    print("Datas: " + (", ".join(resultado["datas"]) or "-"))
    if resultado["valores"]:
        print("Valores: " + ", ".join(f"{valor:.2f} MT" for valor in resultado["valores"]))
    else:
        print("Valores: -")
