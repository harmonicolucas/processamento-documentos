"""Normalizacao leve do texto de entrada."""


def normalizar(texto):
    return texto.replace("\r\n", "\n").strip()


def em_minusculas(texto):
    return normalizar(texto).lower()
