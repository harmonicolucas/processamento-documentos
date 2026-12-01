"""Datas dd/mm/aaaa e valores em MT ou MZN."""

import re

DATA = re.compile(r"\b(\d{2})/(\d{2})/(\d{4})\b")
VALOR = re.compile(
    r"((?:\d{1,3}(?:[ .]\d{3})+|\d+)(?:,\d{2})?)\s*(?:MT|MZN)\b",
    re.IGNORECASE,
)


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
