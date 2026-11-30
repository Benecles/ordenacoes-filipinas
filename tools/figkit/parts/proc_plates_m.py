"""Portrait (_m) phone forms for Processo Civil I Aula 01 and Aula 01 Pedidos (MOBILE.md §3).
All labels and facts are taken verbatim from their desktop parts; article numbers and dates stay in ink."""
from . import proc_hand as P

PLATES = {
    # ── AULA 01 HERO ──
    'a01_hero': dict(
        aria='Autos do procedimento comum: da petição inicial ao cumprimento (versão vertical)',
        head='Autos · procedimento comum · fase de conhecimento',
        rows=[
            dict(title='Petição inicial · postular', sub='juízo · partes · causa de pedir · pedido · valor · provas · altera sem a ré', col='dif', solid=True),
            dict(title='Citação → Contestação', sub='altera com consentimento da ré', col='dif'),
            dict(title='Saneamento · organizar', sub='estabiliza · acordo posterior: duas leituras no cap. 06', col='conc'),
            dict(title='Instrução · instruir', sub='produção das provas admitidas'),
            dict(title='Sentença · decidir', sub='acolhe ou rejeita os pedidos formulados', col='dif', solid=True),
            dict(title='Cumprimento', sub='efetivação do direito reconhecido'),
        ],
    ),
    'a01_percurso': dict(
        aria='Percurso nas instâncias: primeiro grau, TJ/TRF, STF/STJ (versão vertical)',
        head='Fase de conhecimento · instâncias',
        rows=[
            dict(title='Primeiro grau', sub='postular · organizar · instruir · decidir · liquidação (se genérica) · cumprir · decidir e efetivar o direito no caso', col='dif', solid=True),
            dict(title='TJ / TRF · segundo grau', art='arts. 1.009 e 1.015', sub='revê as decisões · apelação da sentença · interlocutória: agravo de instrumento ou apelação', col='dif'),
            dict(title='STF / STJ', sub='interpretam o direito constitucional e federal e formam precedentes'),
        ],
    ),
    'a01_peticao': dict(
        aria='Estrutura da petição inicial de Cecília (versão vertical)',
        head='Petição inicial · Cecília em face de Oficina Horizonte',
        rows=[
            dict(title='I · Juízo · II · Partes', sub='Ao juízo competente · Cecília e Oficina Horizonte (endereço conhecido; CPF/CNPJ desconhecido)'),
            dict(title='III · Causa de pedir', sub='Entregou a máquina de costura para conserto; prazo venceu sem devolução; alugou outra e guardou recibos'),
            dict(title='IV · Pedido', sub='Entrega da máquina e reembolso do aluguel', col='dif', solid=True),
            dict(title='V · Valor · Provas · Audiência', sub='Soma dos pedidos · recibos e comprovante da entrega · interesse na conciliação'),
        ],
    ),
    'a01_pedidos': dict(
        aria='Cumulação simples, pedido subsidiário e alternativo (versão vertical)',
        rows=[
            dict(title='Cumulação simples', art='art. 327', sub='entrega + reembolso · ambos podem ser acolhidos', col='dif', solid=True),
            dict(title='Pedido subsidiário', art='art. 326, caput', sub='1 e 2 · se o principal não for acolhido', col='dif'),
            dict(title='Sem preferência · alternativo', art='art. 326, parágrafo único', sub='máquina ou equivalente · qualquer um satisfaz a autora'),
        ],
        footer='O equivalente é uma formulação hipotética: exige fundamento no direito material.',
    ),
    'a01_medida': dict(
        aria='Pedido certo, determinado, genérico e valor da causa (versão vertical)',
        head='Valor da causa na data da propositura',
        rows=[
            dict(title='Certo e determinado', art='arts. 322 e 324', sub='o pedido identifica o bem e dimensiona seu alcance', col='dif', solid=True),
            dict(title='Pedido genérico', art='art. 324, § 1º', sub='ações universais · consequências ainda indetermináveis · ato a ser praticado pelo réu'),
            dict(title='Pedidos cumulados e alternativos', sub='cumulados: soma de todos os valores · alternativos: entra o de maior valor', col='dif'),
        ],
    ),
    'a01_revisao': dict(
        aria='Dados da citação, emenda e alteração do pedido (versão vertical)',
        head='Revisão da petição inicial',
        rows=[
            dict(title='Dados para a citação', art='art. 319, §§ 1º–3º', sub='examinar se os dados permitem a citação'),
            dict(title='Emenda · completar o valor', art='art. 321', sub='completar o valor da causa', col='dif'),
            dict(title='Alteração · outra pretensão', art='art. 329', sub='reparação de dano novo · acrescentar outra pretensão', col='conc'),
        ],
    ),
    'a01_janelas': dict(
        aria='Três janelas de alteração do pedido (versão vertical)',
        rows=[
            dict(title='Até a citação', art='art. 329, I', sub='o autor altera sem precisar do consentimento da ré', col='dif', solid=True),
            dict(title='Da citação ao saneamento', art='art. 329, II', sub='consentimento da ré · manifestação em no mínimo 15 dias · prova suplementar', col='dif'),
            dict(title='Depois do saneamento', art='art. 190 / art. 329', sub='fechada ao ato unilateral · Marinoni admite acordo pelo art. 190; Didier lê a vedação e a critica', col='conc'),
        ],
    ),
    'a01_fecho': dict(
        aria='Da petição inicial ao dispositivo da sentença (versão vertical)',
        rows=[
            dict(title='Petição inicial · Cecília', art='art. 321', sub='entrega da máquina · reembolso do aluguel · valor completado'),
            dict(title='Outra pretensão', art='art. 329', sub='reparação de dano novo · entrada condicionada', col='conc'),
            dict(title='Sentença · dispositivo', art='arts. 141 e 492', sub='alegações e provas examinadas · acolher ou rejeitar entrega e reembolso', col='dif', solid=True),
        ],
    ),

    # ── AULA 01 PEDIDOS ──
    'ped_hero': dict(
        aria='Quatro verbos do pedido: interpretar, corrigir, estabilizar, julgar (versão vertical)',
        rows=[
            dict(title='1 · Interpretar', art='art. 322, § 2º', sub='Lê-se a petição inteira, segundo a boa-fé.', col='dif'),
            dict(title='2 · Corrigir', art='arts. 321 e 330', sub='Emenda em 15 dias úteis; sem ela, indeferimento.', col='dif'),
            dict(title='3 · Estabilizar', art='art. 329 · art. 190', sub='Livre até a citação; depois, só com o réu; após o saneamento, pela convenção do art. 190.', col='conc'),
            dict(title='4 · Julgar', art='arts. 141 e 492', sub='Congruência: nada além, fora nem aquém.', col='dif', solid=True),
        ],
    ),
    'ped_vias': dict(
        aria='Vias de satisfação: mandamental, executiva e condenatória (versão vertical)',
        head='Sentença → satisfação',
        rows=[
            dict(title='Mandamental · executividade intrínseca', sub='ordem de entrega, com multa · a multa pressiona a oficina a devolver a máquina', col='dif'),
            dict(title='Executiva · executividade intrínseca', sub='busca e apreensão · vai buscar a máquina sem outro processo', col='dif', solid=True),
            dict(title='Condenatória · executividade extrínseca', sub='reembolso do aluguel · só se a oficina deixar de pagar · liquidação se necessário'),
        ],
    ),
    'ped_apelacao': dict(
        aria='Devolução do pedido subsidiário na apelação (versão vertical)',
        head='Sentença → Acórdão · apelação da oficina',
        rows=[
            dict(title='Cruz e Tucci', sub='devolve só o capítulo do principal'),
            dict(title='Didier', art='art. 1.013, § 3º, III', sub='pedido omitido, causa pronta: tribunal pode examinar o pedido de reserva', col='dif', solid=True),
        ],
    ),
    'ped_especies': dict(
        aria='Espécies de cumulação de pedidos (versão vertical)',
        rows=[
            dict(title='Próprias · querem-se todos', sub='simples (entrega e reembolso) · sucessiva (filiação e alimentos: o primeiro condiciona o segundo)', col='dif', solid=True),
            dict(title='Impróprias · no máximo um', sub='subsidiária (entrega e equivalente) · alternativa (devolver ou entregar outra)', col='dif'),
        ],
    ),
    'ped_tutela': dict(
        aria='Tutela específica e conversão em perdas e danos (versão vertical)',
        rows=[
            dict(title='Multa · busca e apreensão', sub='a técnica se ajusta; o objeto continua sendo a máquina', col='dif', solid=True),
            dict(title='Perdas e danos', art='art. 499', sub='a pedido do autor ou se impossíveis a tutela específica e o resultado prático equivalente', col='conc'),
        ],
    ),
    'ped_tempo': dict(
        aria='Estabilização da demanda no tempo (versão vertical)',
        rows=[
            dict(title='Inicial até citação · livre', sub='modificar sem consentimento', col='dif', solid=True),
            dict(title='Citação ao saneamento · com o réu', sub='consentimento, mesmo do revel', col='dif'),
            dict(title='Após o saneamento · por convenção', art='art. 190', sub='reabre debate e prova', col='conc'),
        ],
    ),
    'ped_revisional': dict(
        aria='Parcela incontroversa e controvertida na revisional (versão vertical)',
        rows=[
            dict(title='Incontroverso', art='art. 330, § 3º', sub='pago no tempo e modo contratados', col='dif', solid=True),
            dict(title='Controvertido', sub='decisão provisória'),
        ],
    ),
}


def build(p):
    spec = PLATES[p['id']]
    return P.portrait_plate(
        spec['aria'],
        spec['rows'],
        head=spec.get('head'),
        footer=spec.get('footer'),
        spine=spec.get('spine', True),
    )
