"""Medida paralela entre intenção pública da Coroa e intenções privadas (Cap. 4).

Object: a dual parallel measure comparing the Crown's public intention (cédulas, instruções reais,
nomeações do Conselho das Índias — sustaining the just title in blue) against individual intentions
(greed for silver and gold, war excesses in orange — admitted yet punished without voiding the
title) and probabilistic/prudencialist execution on concrete cases.
"""
from . import svg as S
from .mj02_portulano import line, label, port


def _desktop():
    w, h = 820, 260
    x0, x1 = 56, 764
    y_pub = 90
    y_priv = 202
    split_x = 426

    out = [
        # Upper beam: Public intention (blue) with graduated measure ticks
        label(x0, 38, "INTENÇÃO PÚBLICA · COROA E CONSELHO DAS ÍNDIAS", size=12.5, tone=S.DIF),
        line(x0, y_pub, x1, y_pub, S.DIF, 2.8),
        port(x0, y_pub, S.DIF, 4.5),
        port(320, y_pub, S.DIF, 4.2),
        port(560, y_pub, S.DIF, 4.2),
        port(x1, y_pub, S.DIF, 4.5),
        *[line(tx, y_pub - 5, tx, y_pub + 5, S.DIF, 1.0) for tx in range(120, 740, 80)],
        label(x0, 66, "leis e cédulas reais", kind="gloss", size=12.5, tone=S.INK),
        label(320, 66, "instruções de zelo apostólico", kind="gloss", anchor="middle", size=12.5, tone=S.INK),
        label(560, 66, "escolha de ministros", kind="gloss", anchor="middle", size=12.5, tone=S.INK),
        label(x1, 118, "basta à boa-fé do justo título", kind="gloss", anchor="end", size=13, tone=S.DIF),
        # Lower beam: Individual intentions split between greed/excesses (orange) and prudential execution (blue)
        label(x0, 152, "INTENÇÕES INDIVIDUAIS E PRÁTICA CONCRETA", size=12.5, tone=S.INK),
        line(x0, y_priv, split_x - 16, y_priv, S.CONC, 2.4),
        line(split_x - 16, y_priv - 11, split_x - 16, y_priv + 11, S.CONC, 2.0),
        port(x0, y_priv, S.CONC, 4.2),
        label(x0, 180, "cobiça de ouro e prata · abusos admitidos", kind="gloss", size=12.5, tone=S.CONC),
        label(x0, 232, "não vicia o título · sujeita à justiça penal", size=12.5, tone=S.CONC),
        line(split_x + 16, y_priv, x1, y_priv, S.DIF, 2.2, stroke_dasharray="6 4"),
        port(x1, y_priv, S.DIF, 4.2),
        label(x1, 180, "execução prudencialista (probabilismo)", kind="gloss", anchor="end", size=12.5, tone=S.DIF),
        label(x1, 232, "caso concreto pode exigir solução diversa", size=12.5, anchor="end", tone=S.INK2),
        # Connecting dashed projection showing royal oversight over private action
        line(320, y_pub + 6, 320, y_priv - 16, S.GRID, 1.0, stroke_dasharray="3 3"),
    ]
    return S.svg(w, h, "Comparação entre intenção pública da Coroa e intenções privadas", out)


def _portrait():
    w, h = 350, 385
    out = [
        line(28, 36, 28, 166, S.DIF, 2.8),
        port(28, 36, S.DIF, 4.2),
        port(28, 166, S.DIF, 4.2),
        label(44, 52, "INTENÇÃO PÚBLICA (COROA)", size=12.5, tone=S.DIF),
        label(44, 76, "cédulas, instruções e nomeações", size=12.5, tone=S.INK),
        label(44, 102, "zelo apostólico e boa-fé formal", kind="gloss", size=12.5, tone=S.INK2),
        label(44, 134, "→ sustenta o justo título real", size=12.5, tone=S.DIF),

        line(28, 198, 28, 286, S.CONC, 2.4),
        line(18, 286, 38, 286, S.CONC, 1.8),
        label(44, 212, "INTENÇÕES PRIVADAS · ABUSOS", size=12.5, tone=S.CONC),
        label(44, 236, "cobiça de prata/ouro admitida", size=12.5, tone=S.INK),
        label(44, 262, "punição penal, sem anular título", kind="gloss", size=12.5, tone=S.CONC),

        line(28, 314, 28, 370, S.DIF, 2.0, stroke_dasharray="5 3"),
        label(44, 328, "PRÁTICA PRUDENCIALISTA", size=12.5, tone=S.DIF),
        label(44, 354, "probabilismo diante do caso", kind="gloss", size=12.5, tone=S.INK2),
    ]
    return S.svg(w, h, "Intenção pública vs. intenções privadas (telefone)", out)


def build(params):
    if params.get("portrait", False):
        return _portrait(), []
    return _desktop(), []
