"""Junta classificacao e extracao num unico resultado."""

from .classificador import classificar
from .extrator import extrair_datas, extrair_valores
from .texto import normalizar


def processar(texto):
    limpo = normalizar(texto)
    tipo, pontos = classificar(limpo)
    return {
        "tipo": tipo,
        "datas": extrair_datas(limpo),
        "valores": extrair_valores(limpo),
        "pontos": pontos,
    }
