import sys
from pathlib import Path

from .servico import processar


def main(argv):
    origem = Path(argv[1]) if len(argv) > 1 else None
    conteudo = origem.read_text(encoding="utf-8") if origem else sys.stdin.read()
    resultado = processar(conteudo)
    print(f"Tipo: {resultado['tipo']}")
    print("Datas: " + (", ".join(resultado["datas"]) or "-"))
    if resultado["valores"]:
        print("Valores: " + ", ".join(f"{valor:.2f} MT" for valor in resultado["valores"]))
    else:
        print("Valores: -")
    print("Pontos: " + ", ".join(f"{tipo}={pontos}" for tipo, pontos in resultado["pontos"].items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
