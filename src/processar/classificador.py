"""Conta palavras proprias de cada tipo de documento."""

from .texto import em_minusculas

TIPOS = {
    "fatura": ("fatura", "factura", "nuit", "iva"),
    "recibo": ("recibo", "recebemos"),
    "contrato": ("contrato", "clausula", "partes"),
    "identificacao": ("bilhete de identidade", "data de nascimento", "nacionalidade"),
}


def pontuar(texto):
    baixo = em_minusculas(texto)
    return {tipo: sum(1 for palavra in palavras if palavra in baixo) for tipo, palavras in TIPOS.items()}


def classificar(texto):
    pontos = pontuar(texto)
    melhor = max(pontos, key=pontos.get)
    if pontos[melhor] == 0:
        return "desconhecido", pontos
    return melhor, pontos
