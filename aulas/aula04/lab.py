"""Laboratório 4 — seleção: quem adere, quanto custa e quanto alivia a ponta.

Uso: python aulas/aula04/lab.py
Tarefas:
1. Confira a tabela da aula (custo de troca 0 e 60) por simulação.
2. Suponha que cada aderente desloque 10% do consumo de ponta (`desloca=0.1`). Quanto a ponta total cai?
3. Troque a distribuição do consumo na ponta por uma concentrada perto de 12%. O que acontece com a perda?
"""
from __future__ import annotations

import numpy as np

GANHO_BASE, INCLINACAO = 120.19, 965.59      # R$/MWh: 744,24 - 624,05 e 1589,64 - 624,05


def simular(custo: float, desloca: float = 0.0, n: int = 200_000, s_max: float = 0.4, seed: int = 0) -> dict:
    """Consumidores com fração s na ponta, uniforme em [0, s_max], e o mesmo custo de troca (R$/MWh).
    `desloca`: fração do consumo de ponta que o aderente leva para fora de ponta, sem desconforto."""
    s = np.random.default_rng(seed).uniform(0, s_max, n)
    s_novo = s * (1 - desloca)
    ganho = GANHO_BASE - INCLINACAO * s_novo
    adere = ganho > custo
    return dict(adesao=float(adere.mean()), perda=float((ganho * adere).mean()),
                queda_ponta=float(((s - s_novo) * adere).sum() / s.sum()))


def variancia_fatura(precos: np.ndarray, kwh: np.ndarray, desvio: float = 0.2) -> float:
    return float(desvio ** 2 * np.sum((np.asarray(precos) * np.asarray(kwh)) ** 2))


def main() -> None:
    for custo in (0, 60):
        for d in (0.0, 0.1):
            r = simular(custo, d)
            print(f"custo {custo:2d}, desloca {d:.0%}: adesão {r['adesao']:.1%}, perda R$ {r['perda']:.1f}/MWh, "
                  f"queda da ponta {r['queda_ponta']:.2%}")
    conv, br = [0.74424] * 3, [1.58964, 1.01134, 0.62405]
    for q in ([20, 10, 170], [60, 20, 120]):
        print(q, "variância:", round(variancia_fatura(conv, q)), "na Convencional,", round(variancia_fatura(br, q)), "na Branca")


if __name__ == "__main__":
    main()
