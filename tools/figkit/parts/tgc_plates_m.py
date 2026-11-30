"""Portrait (_m) phone forms for static Contratos plates (MOBILE.md §3, mobile-pass-2.md).
Every label and fact is taken verbatim from its desktop part — zero invented labels, zero desktop edits."""
from . import tgc01_hand as H

PLATES = {
    # ── AULA 01 ──
    'a01_peneira': dict(
        aria='Do fato natural ao contrato (versão vertical)',
        head='Há ato humano? A vontade conforma os efeitos?',
        rows=[
            dict(title='Nascimento, morte', sub='fato natural: efeitos jurídicos sem ato humano algum'),
            dict(title='Tomada de posse', sub='ato-fato: os efeitos prescindem da conformação'),
            dict(title='Domicílio', sub='ato em sentido estrito: a lei predetermina os efeitos'),
            dict(title='Testamento', sub='negócio unilateral: dispensa o encontro de vontades'),
            dict(title='Promessa de recompensa', sub='vincula quem promete, sem contrato com quem a lê'),
            dict(title='Contrato', sub='acordo que conforma os próprios efeitos (compra e venda, seguro, doação)', col='dif', solid=True),
        ],
    ),
    'a01_muralha': dict(
        aria='Da forma solene ao consentimento (versão vertical)',
        head='Obrigação exigível',
        rows=[
            dict(title='Direito Romano', sub='verbis, litteris, re, consensu · stipulatio: forma que dá força · só quatro consensuais: venda, locação, mandato, sociedade'),
            dict(title='Idade Média', sub='canonistas: faltar à palavra é pecado; costumes mercantis e direito natural: consenso'),
            dict(title='Códigos modernos', sub='Código francês de 1804: consentir basta; restam os de forma e de entrega (formais, reais)', col='dif', solid=True),
        ],
    ),
    'a01_circulacao': dict(
        aria='Operação econômica e circulação de riqueza (versão vertical)',
        head='Ordem jurídica · circulação de riqueza',
        rows=[
            dict(title='Contrato · acordo', sub='seguro, doação, comodato · circulação entre patrimônios', col='dif', solid=True),
            dict(title='Herança', sub='circulação de riqueza fora do acordo contratual'),
        ],
    ),
    'a01_cavalheiros': dict(
        aria='Acordo de cavalheiros e limites da ordem jurídica (versão vertical)',
        head='Ordem jurídica',
        rows=[
            dict(title='Carta de intenções · acordo de cavalheiros', sub='sem contrato · palavra dada'),
            dict(title='Conflito ou pretensão resistida', sub='abuso de direito · enriquecimento sem causa · boa-fé objetiva: expectativa legítima, deveres de solicitude, danos', col='conc', solid=True),
        ],
    ),
    'a01_alcance': dict(
        aria='Alcance do conceito de consumidor no CDC (versão vertical)',
        head='Fase pré-contratual · contratação · pós-contratual',
        rows=[
            dict(title='Consumidor padrão', art='art. 2º', sub='adquire ou utiliza como destinatário final', col='dif', solid=True),
            dict(title='Coletividade', art='art. 2º, p. único', sub='coletividade que intervém na relação'),
            dict(title='Vítimas do evento', art='art. 17', sub='acidente de consumo', col='conc'),
            dict(title='Pessoas expostas', art='art. 29', sub='pessoas expostas às práticas comerciais'),
        ],
    ),
    'a01_riscado': dict(
        aria='Três casos de revisão judicial de cláusulas (versão vertical)',
        rows=[
            dict(title='1 · Seguro de furto de veículo', art='TJSP · 6 set. 2012', sub='perda do direito à indenização → só a perda do desconto no prêmio · cláusula nula: art. 51, IV e § 1º, II; art. 47', col='conc'),
            dict(title='2 · Plano de saúde coletivo', art='TJSP · 6 ago. 2013', sub='denúncia imotivada, aviso de sessenta dias → justa expectativa de renovação · abuso do direito de resilir · função social, boa-fé objetiva', col='conc'),
            dict(title='3 · Promessa de venda do mesmo imóvel', art='TJSP · Ap 4009674', sub='extinção do contrato sem pedido → continuidade por novação · pedido alternativo: outro lote', col='dif', solid=True),
        ],
    ),
    'a01_finalismo': dict(
        aria='Finalismo, maximalismo e vulnerabilidade (versão vertical)',
        head='Vulnerabilidade do adquirente profissional',
        rows=[
            dict(title='Maximalismo', sub='basta a destinação fática'),
            dict(title='Finalismo', sub='destinação fática e econômica · uso próprio fora da atividade', col='dif'),
            dict(title='Ingressos · capital de giro', sub='uso na atividade produtiva sem prova · CDC afastado nos casos julgados', col='conc'),
            dict(title='Seguro da frota', sub='uso profissional + vulnerabilidade provada: transportadora consumidora; cobertura continua delimitada', col='dif', solid=True),
        ],
        footer='Posições qualitativas; sem escala numérica.',
    ),

    # ── AULA 03 ──
    'a03_relogio': dict(
        aria='Prazos de aceitação da proposta (versão vertical)',
        rows=[
            dict(title='Presente, sem prazo', art='art. 428, I', sub='aceitação imediata'),
            dict(title='Ausente, sem prazo', art='art. 428, II', sub='tempo razoável para a resposta chegar', col='dif'),
            dict(title='Ausente, com prazo', art='art. 428, III', sub='resposta expedida dentro do prazo', col='dif', solid=True),
        ],
    ),
    'a03_vontade': dict(
        aria='Manifestação expressa, tácita e silêncio (versão vertical)',
        head='A vontade no cordão',
        rows=[
            dict(title='Expressa', sub='palavras ou gestos inteligíveis · o lance gestual em leilão', col='dif'),
            dict(title='Tácita', sub='conduta inequívoca · enviar a mercadoria pedida · iniciar a execução compatível com a oferta', col='dif'),
            dict(title='Silêncio', art='art. 111', sub='em regra não aceita · convenção anterior · relações sucessivas · proposta solicitada · benefício exclusivo', col='conc'),
        ],
    ),
    'a03_sistemas': dict(
        aria='Sistemas de conclusão do contrato entre ausentes (versão vertical)',
        head='Expedição mitigada · arts. 433–435',
        rows=[
            dict(title='Declaração', sub='formação no momento em que o oblato redige a resposta'),
            dict(title='Expedição', art='art. 434', sub='a regra do art. 434 · mitigada pela retratação oportuna (art. 433), compromisso de esperar e chegada no prazo convencionado', col='dif', solid=True),
            dict(title='Recepção', sub='preferida por Medeiros da Fonseca'),
            dict(title='Informação', sub='critério distinto dos demais'),
            dict(title='Lugar', art='art. 435', sub='onde foi proposto'),
        ],
    ),
    'a03_atlas': dict(
        aria='Lugar da proposta, expedição e retratação (versão vertical)',
        rows=[
            dict(title='Lugar da proposta', art='art. 435', sub='o contrato se localiza aqui', col='dif', solid=True),
            dict(title='Lugar da aceitação', art='art. 434', sub='expedição da aceitação'),
            dict(title='Chegada ao proponente', art='art. 433', sub='a retratação que chega aqui impede a aceitação', col='conc'),
        ],
    ),

    # ── AULA 04 ──
    'a04_triptico': dict(
        aria='Três tipos de contrato preliminar (versão vertical)',
        rows=[
            dict(title='Bilateral', sub='obriga ambas as partes', col='dif', solid=True),
            dict(title='Unilateral', art='art. 466', sub='obriga apenas uma delas', col='dif'),
            dict(title='Opção', sub='exercer a faculdade no prazo'),
        ],
    ),
    'a04_opcao': dict(
        aria='Prazo da opção contratual (versão vertical)',
        rows=[
            dict(title='Prazo da opção', sub='o ofertante não pode retirar a oferta', col='dif'),
            dict(title='O oblato aceita', sub='contrato concluído, sem nova manifestação do ofertante', col='dif', solid=True),
            dict(title='Prazo vencido', sub='o titular fica livre', col='conc'),
        ],
    ),
    'a04_talao': dict(
        aria='Arras: canhoto do sinal entregue (versão vertical)',
        head='Canhoto · sinal entregue',
        rows=[
            dict(title='Contrato confirmado', sub='imputação ou restituição', col='dif', solid=True),
            dict(title='Sem arrependimento', sub='mínimo indenizatório', col='dif'),
            dict(title='Com arrependimento', sub='limite indenizatório', col='conc'),
        ],
        footer='A entrega ocorre agora; a função da quantia depende do que foi pactuado.',
    ),

    # ── AULA 05 ──
    'a05_remedios': dict(
        aria='Remédios para vícios redibitórios (versão vertical)',
        rows=[
            dict(title='Redibir', sub='desfaz o contrato · restitui a coisa e o preço', col='conc'),
            dict(title='Quanti minoris', sub='conserva a coisa · abatimento proporcional', col='dif', solid=True),
            dict(title='Perdas e danos', art='art. 443', sub='só quando o alienante conhecia o defeito', col='conc'),
        ],
    ),
    'a05_calendario': dict(
        aria='Prazos decadenciais de vícios no CC e no CDC (versão vertical)',
        rows=[
            dict(title='CC 445 · Móvel', art='30 dias', sub='regra: entrega efetiva', col='dif'),
            dict(title='CDC 26 · Não durável', art='30 dias', sub='aparente: entrega / fim do serviço', col='dif'),
            dict(title='CDC 26 · Durável', art='90 dias (1–30 · 31–60 · 61–90)', sub='vício oculto: contar da evidência do defeito', col='dif', solid=True),
        ],
    ),
    'a05_autos': dict(
        aria='Cadeia da evicção no caso Vandir / Philips / Onogás (versão vertical)',
        rows=[
            dict(title='Execução fiscal', sub='causa anterior à compra', col='conc'),
            dict(title='Onogás', sub='proprietária anterior'),
            dict(title='Philips', sub='alienante'),
            dict(title='Vandir · adquirente em 2002', sub='matrículas · certidões de 2006 · ineficácia + arresto: perda iminente', col='dif', solid=True),
        ],
        footer='Não era preciso aguardar o leilão.',
    ),
    'a05_exame': dict(
        aria='Vício redibitório vs evicção (versão vertical)',
        rows=[
            dict(title='Vício redibitório', sub='o que se examina: defeito material da coisa · quando: na tradição', col='dif'),
            dict(title='Evicção', sub='o que se examina: vício do título, causa jurídica anterior · quando: na formalização do negócio', col='dif', solid=True),
            dict(title='Fora da garantia', sub='a turbação de fato: invasores, furto posterior', col='conc'),
        ],
    ),
    'a05_formacao': dict(
        aria='Formação consensual, real, solene e forma para prova (versão vertical)',
        head='Acordo · segundo ato',
        rows=[
            dict(title='Consensual', sub='compra e venda de móvel · acordo forma o contrato; segundo ato cumpre', col='dif', solid=True),
            dict(title='Real', sub='comodato e depósito · só o acordo não basta; entrega constitui o contrato'),
            dict(title='Solene', sub='escritura pública · só o acordo não basta; forma constitui o contrato', col='conc'),
            dict(title='Forma para prova', sub='escrita por conveniência · acordo forma o contrato; escrita serve de prova'),
        ],
    ),
    'a05_tally': dict(
        aria='Venda com preço parcelado vs locação (versão vertical)',
        rows=[
            dict(title='Venda com preço parcelado', sub='esgota o preço ajustado', col='dif'),
            dict(title='Locação', sub='o uso continua no período seguinte', col='dif', solid=True),
        ],
        footer='Fracionar um preço e remunerar períodos de uso têm funções diferentes.',
    ),

    # ── AULA 07 ──
    'a07_doacao': dict(
        aria='Sequência documental da doação sem encargo (versão vertical)',
        rows=[
            dict(title='Instrumento particular', art='22.11.2012', sub='encargo: construir a “Arena Cultural”'),
            dict(title='Aditivo', sub='poucos dias depois · inexiste encargo', col='conc'),
            dict(title='Escritura pública', art='forma do art. 108', sub='doação pura e simples', col='dif', solid=True),
        ],
        footer='O encargo não passou à escritura; a doação ficou pura e simples.',
    ),
    'a07_ledger': dict(
        aria='Regras de Pothier e onde reaparecem no Código Civil (versão vertical)',
        head='Regra de Pothier → onde reaparece',
        rows=[
            dict(title='1ª Regra', art='art. 112', sub='a intenção comum das partes → a intenção declarada', col='dif'),
            dict(title='4ª e 5ª Regras', art='art. 113, § 1º, II', sub='o uso do país e as cláusulas de uso → usos e práticas do mercado', col='dif'),
            dict(title='7ª Regra', art='art. 113, § 1º, IV', sub='a dúvida contra quem estipulou → a favor de quem não redigiu', col='dif'),
            dict(title='Lei de 2019 (sem regra de Pothier)', art='art. 113, § 1º, I e § 2º', sub='comportamento posterior e regras pactuadas', col='dif', solid=True),
        ],
    ),
    'a07_extrema': dict(
        aria='Interpretação do contrato gratuito vs oneroso (versão vertical)',
        rows=[
            dict(title='Contrato gratuito', art='art. 114', sub='dá o devedor, recebe o credor · leitura estrita: não vai além do que se deu', col='conc'),
            dict(title='Contrato oneroso', sub='dá o devedor, recebe o credor · equitativo equilíbrio entre os interesses', col='dif', solid=True),
        ],
    ),

    # ── AULA 08 ──
    'a08_encaixes': dict(
        aria='Crédito, dívida, posição contratual e subcontrato (versão vertical)',
        head='Direitos · deveres · exceções',
        rows=[
            dict(title='Crédito', sub='transmissão isolada do direito de crédito'),
            dict(title='Dívida', sub='transmissão isolada do dever de prestar'),
            dict(title='Posição contratual', sub='direitos, deveres e exceções passam juntos', col='dif', solid=True),
            dict(title='Subcontrato', sub='base preservada · vínculo derivado', col='dif'),
        ],
    ),
    'a08_silencio': dict(
        aria='O que se pede a quem permanece e o valor do silêncio (versão vertical)',
        head='Figura · consentimento e silêncio',
        rows=[
            dict(title='Cessão de crédito', art='art. 290', sub='ciência do devedor, sem autorização'),
            dict(title='Assunção de dívida', art='art. 299', sub='consentimento expresso do credor · silêncio vale recusa, depois do prazo', col='conc'),
            dict(title='Imóvel hipotecado', art='art. 303', sub='credor notificado, trinta dias para impugnar · silêncio vale assentimento tácito', col='dif'),
            dict(title='Locação predial', art='Lei 8.245/91, art. 13', sub='consentimento prévio e escrito'),
            dict(title='Posição inteira (cedido)', sub='concordância de quem permanece · silêncio só nas condições do art. 111', col='dif', solid=True),
        ],
    ),
    'a08_sucessoes': dict(
        aria='Continuidade legal: morte, estabelecimento e locação (versão vertical)',
        rows=[
            dict(title='Morte (falecido → herdeiros)', art='art. 1.784', sub='a herança passa com a abertura da sucessão · só se extinguem as obrigações personalíssimas', col='dif'),
            dict(title='Estabelecimento (alienante → adquirente)', art='art. 1.148', sub='o adquirente se sub-roga nos contratos · terceiros rescindem em noventa dias', col='dif'),
            dict(title='Locação (herdeiros, cônjuge, adquirente)', art='Lei 8.245/91 · arts. 8º, 10 e 12', sub='a lei prevê as modalidades de continuidade', col='dif', solid=True),
        ],
    ),
    'a08_pelicula': dict(
        aria='REsp 356.383/SP: posição transmitida na cessão (versão vertical)',
        head='REsp 356.383/SP · posição transmitida',
        rows=[
            dict(title='Arrendadora · cedida', sub='permanece no vínculo'),
            dict(title='Arrendatária original → sucessora · cessionária', sub='créditos · débitos · defesas passam com a película da sucessora', col='dif', solid=True),
        ],
    ),

    # ── AULA 09 ──
    'a09_causas': dict(
        aria='Causas de revisão na formação e na execução (versão vertical)',
        head='Programa contratual',
        rows=[
            dict(title='Na formação', sub='cláusula abusiva · lesão', col='conc'),
            dict(title='Na execução', sub='imprevisão · quebra da base', col='dif', solid=True),
        ],
    ),
    'a09_diptico': dict(
        aria='Lesão na celebração vs imprevisão depois (versão vertical)',
        rows=[
            dict(title='Lesão · na celebração', art='CC 157 · valores ao contratar', sub='assinatura → cumprimento · desproporção originária', col='conc'),
            dict(title='Imprevisão · depois', art='CC 478 · evento e risco a apurar', sub='assinatura → cumprimento · alteração superveniente', col='dif', solid=True),
        ],
    ),
    'a09_genealogia': dict(
        aria='Genealogia doutrinária da base do negócio e imprevisão (versão vertical)',
        rows=[
            dict(title='Rebus sic stantibus', sub='estado das coisas'),
            dict(title='Windscheid', sub='pressuposição · 1850'),
            dict(title='Oertmann', sub='base subjetiva · 1921'),
            dict(title='Larenz', sub='base objetiva', col='dif'),
            dict(title='Imprevisão', art='CC 317 / 478', sub='evento e repercussão não previstos', col='dif', solid=True),
        ],
    ),
    'a09_crivo': dict(
        aria='Crivo do art. 478 e quatro casos julgados (versão vertical)',
        head='Execução continuada · extraordinário · fora da álea',
        rows=[
            dict(title='Soja de safra futura', sub='cotação em bolsa: a oscilação diária é inerente', col='conc'),
            dict(title='Bingo mantido por liminar', sub='a cassação das liminares era conhecida das duas partes', col='conc'),
            dict(title='Compra de maquinário', sub='preço e pagamento prefixados, sem menção ao câmbio', col='conc'),
            dict(title='Swap', sub='a oscilação prevista é o risco do negócio', col='conc'),
        ],
    ),
    'a09_base': dict(
        aria='Circunstância comum e quebra da base objetiva (versão vertical)',
        rows=[
            dict(title='Circunstância comum', sub='fim compartilhado sustenta a operação · a base comum sob as duas partes', col='dif'),
            dict(title='Circunstância desaparecida', sub='o cumprimento ainda é possível, mas a utilidade comum se perdeu', col='conc', solid=True),
        ],
    ),

    # ── AULA 10 ──
    'a10_formas': dict(
        aria='Atração da forma no distrato (versão vertical)',
        head='Contrato → distrato',
        rows=[
            dict(title='Forma livre', sub='devolver mercadorias ou chaves já exprime o acordo', col='dif'),
            dict(title='Escritura voluntária', sub='adotada na venda de um móvel, não obriga a distratar por escritura', col='dif'),
            dict(title='Forma exigida', art='art. 108', sub='o instrumento particular não basta', col='conc', solid=True),
        ],
    ),
    'a10_limites': dict(
        aria='Quatro limites à resolução por inadimplemento (versão vertical)',
        rows=[
            dict(title='Mora ainda útil', art='art. 395', sub='o atraso que ainda serve ao fim admite cumprimento tardio', col='dif'),
            dict(title='Adimplemento substancial', art='Enunciado 361', sub='quase tudo cumprido: resta a ação de cobrança, e a parcela faltante continua devida', col='dif'),
            dict(title='Falta do próprio autor', art='FGTS', sub='a vendedora não podia retirar-se enquanto a compradora mantinha a promessa', col='conc'),
            dict(title='Contrato unilateral', sub='falta a reciprocidade da resolução legal: execução coativa ou perdas e danos', col='conc'),
        ],
    ),
}


def build(p):
    spec = PLATES[p['id']]
    return H.portrait_plate(
        spec['aria'],
        spec['rows'],
        head=spec.get('head'),
        footer=spec.get('footer'),
        spine=spec.get('spine', True),
    )
