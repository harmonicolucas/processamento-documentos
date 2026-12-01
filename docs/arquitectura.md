# Arquitectura

| Modulo | Papel |
| --- | --- |
| `texto.py` | Tira espaco nas pontas e unifica a quebra de linha. |
| `classificador.py` | Tabela de expressoes e a contagem. |
| `extrator.py` | Datas e valores. |
| `servico.py` | Um dicionario so, com tipo, datas, valores e pontos. |
| `__main__.py` | Linha de comando. |
| `amostras` | Cinco textos fixos, um por tipo e um recado sem tipo. |

```
PYTHONPATH=src python3 -m processar amostras/fatura.txt
PYTHONPATH=src python3 tests/test_processar.py
```

Nao ha OCR. A entrada ja e texto.
