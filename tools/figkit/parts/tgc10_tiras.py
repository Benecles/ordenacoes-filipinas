"""Two actual settlements: Tânia's distrato and a real-estate resolution.

Amounts and returns come from REsp 1.040.606 and Venosa p.99. The occupation
period is qualitative; the sources give no count to plot. Params: narrow bool.
"""
from . import svg as S
from .tgc01_hand import cord, rule, mark, name, gloss
from .tgc10_arvore import strand


def build(p):
    narrow=p.get('narrow',False)
    W=360 if narrow else 700
    H=468 if narrow else 430
    x=18;end=W-18
    out=[]
    def t(a,b,s,**kw):out.append(gloss(a,b,s,**kw))
    def n(a,b,s,**kw):out.append(name(a,b,s,**kw))
    n(x,25,'Distrato · Tânia',size=13)
    t(x,49,'efeitos e devolução definidos no acordo',size=14)
    paid=end-x
    returned=paid*(28938.36/41521.30)
    t(x,81,'pago',size=13)
    out.append(rule(f'M{x},100 H{end}',S.INK,1.2))
    out.append(rule(f'M{x},95 v10 M{end},95 v10',S.INK,1.2))
    t(x+paid/2,92,'R$ 41.521,30',size=13,anchor='middle')
    t(x,139,'acordado a devolver',size=13)
    out.append(rule(f'M{x},158 H{x+returned:.1f}',S.DIF,2.4))
    out.append(rule(f'M{x},153 v10 M{x+returned:.1f},153 v10',S.DIF,1.2))
    t(x+returned/2,150,'R$ 28.938,36',size=13,anchor='middle',col=S.DIF)
    t(end,194,'6 parcelas mensais',size=14,anchor='end')
    n(x,244,'Resolução · compra e venda',size=13)
    t(x,270,'retorno recíproco',size=14)
    mid=W/2
    t(x,300,'compradores',size=13)
    t(mid,300,'imóvel',size=13,anchor='middle')
    t(end,300,'alienantes',size=13,anchor='end')
    out.append(rule(f'M{x+86},309 H{mid-35}',S.DIF,1.6))
    out.append(rule(f'M{mid+30},309 H{end-85} m9,-5 l-9,5 l9,5',S.DIF,1.6))
    t(x,334,'compradores',size=13)
    t(mid,334,'quantias pagas',size=13,anchor='middle')
    t(end,334,'alienantes',size=13,anchor='end')
    out.append(rule(f'M{end-85},343 H{mid+43}',S.DIF,1.6))
    out.append(rule(f'M{mid-43},343 H{x+86} m9,-5 l-9,5 l9,5',S.DIF,1.6))
    t(x,386,'ocupação',size=13)
    out.append(cord(x+76,end-100,381,amp=5,half=20,taper=24))
    out.append(rule(f'M{end-92},372 L{end-86},390',S.CONC,2))
    t(end,386,'desocupação',size=13,anchor='end')
    if narrow:
        t(x,413,'uso → aluguel mensal',size=14)
        t(x,435,'créditos podem ser compensados',size=14)
    else:
        t(x,413,'uso → aluguel mensal; créditos podem ser compensados',size=14)
    return S.svg(W,H,'Distrato de Tânia e liquidação da resolução de compra e venda',out),[]
