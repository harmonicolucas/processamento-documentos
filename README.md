# Sistema Inteligente de Processamento de Documentos

Quatro modulos em `src/processar`: texto, classificador, extrator e servico. Os exemplos ficam em `amostras/`.

A classificacao conta palavras proprias de cada tipo. Nao e um modelo treinado. O resultado inclui os pontos de cada tipo.

```
PYTHONPATH=src python3 -m processar amostras/fatura.txt
PYTHONPATH=src python3 tests/test_processar.py
```

## Documentacao

- [Arquitectura](docs/arquitectura.md)
- [Taxonomia](docs/taxonomia.md)

Abril de 2024 a junho de 2025.
