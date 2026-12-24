"""Laboratório 1 — duas tarifas e a realimentação da adesão.

Uso: python aulas/aula01/lab.py
Tarefas:
1. Rode e confira os números da aula.
2. Troque o repasse para 0,5 e depois para 0. O que muda no ponto de chegada?
3. Comece com 90 aderentes em vez de 0, com repasse 1. E com 100? Explique a diferença.
4. Aumente o número de cativas de 25 para 100. A adesão plena continua sendo um ponto de repouso?
"""
from __future__ import annotations

PRECOS = {"conv": 744.24, "fora": 624.05, "inter": 1011.34, "ponta": 1589.64}   # R$/MWh, Cosern B1, 22/04/2025


def conta(kwh: float, s_p: float, s_i: float) -> tuple[float, float]:
    """(conta na Convencional, conta na Branca), em R$ por mês, sem tributos."""
    media = PRECOS["fora"] * (1 - s_p - s_i) + PRECOS["inter"] * s_i + PRECOS["ponta"] * s_p
    return kwh / 1000 * PRECOS["conv"], kwh / 1000 * media


def rodadas(inicio: float, repasse: float = 1.0, elegiveis: float = 100, cativas: float = 25, desconto: float = 4,
            custo_max: float = 20, n: int = 60) -> list[float]:
    """Número de aderentes em cada rodada. O repasse é cobrado de quem fica na Convencional."""
    a = [float(inicio)]
    for _ in range(n):
        u = repasse * desconto * a[-1] / (elegiveis + cativas - a[-1])
        a.append(elegiveis * min(1.0, (desconto + u) / custo_max))
    return a


def main() -> None:
    c, b = conta(200, 0.0867795, 0.0687358)
    print(f"Perfil de quem já está na Branca, 200 kWh: convencional R$ {c:.2f}, branca R$ {b:.2f}")
    print("Rodadas a partir de zero:", [round(x, 1) for x in rodadas(0)[:6]], "... chega a", round(rodadas(0)[-1], 2))
    print("Rodadas a partir de 100: ", [round(x, 1) for x in rodadas(100)[:6]])


if __name__ == "__main__":
    main()
