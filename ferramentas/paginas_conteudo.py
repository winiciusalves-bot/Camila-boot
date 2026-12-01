# Conteúdo das páginas internas do site (usado por gerar_paginas.py).
# REGRA: cada afirmação sobre norma tem a referência ao lado e a fonte na lista "fontes".
# Normas federais conferidas em 30/11/2026 no conector Legislação Brasileira (normas.leg.br e compilado do Planalto).
# Decreto estadual 50.473/2026: resumo já publicado na página inicial (fontes: texto do decreto e análise de 09/2026).
# Tabela de prazos de autos: copiada da página inicial (conferida em 06/11/2026).

CONFERIDO_EM = '30/11/2026'
CONFERIDO_DESDE = '06/11/2026'   # normas estaduais do RJ, quadro de prazos e Lei 9.784 foram conferidos em 06 e 07/11/2026

L15190 = '<a href="https://normas.leg.br/?urn=urn:lex:br:federal:lei:2025-08-08;15190" target="_blank" rel="noopener">Lei 15.190/2025 (Lei Geral do Licenciamento Ambiental)</a>, em vigor desde 04/02/2026'
LC140 = '<a href="https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp140.htm" target="_blank" rel="noopener">Lei Complementar 140/2011</a>'
L6938 = '<a href="https://www.planalto.gov.br/ccivil_03/leis/l6938.htm" target="_blank" rel="noopener">Lei 6.938/1981 (Política Nacional do Meio Ambiente)</a>'
D6514 = '<a href="https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2008/decreto/d6514.htm" target="_blank" rel="noopener">Decreto 6.514/2008</a>'
L9605 = '<a href="https://www.planalto.gov.br/ccivil_03/leis/l9605.htm" target="_blank" rel="noopener">Lei 9.605/1998</a>'
DRJ = ('Decreto estadual RJ 50.473/2026: <a href="https://www.mattosfilho.com.br/wp-content/uploads/2026/09/decreto-estadual-no-50473-2026.pdf" target="_blank" rel="noopener">texto do decreto</a> '
       '(cópia publicada por Mattos Filho) e <a href="https://www.mayerbrown.com/pt/insights/publications/2026/09/rio-de-janeiro-decree-amends-environmental-licensing-to-incorporate-lgla-rules" target="_blank" rel="noopener">análise de Mayer Brown, 24/09/2026</a>')
LGPD = '<a href="https://normas.leg.br/?urn=urn:lex:br:federal:lei:2018-08-14;13709" target="_blank" rel="noopener">Lei 13.709/2018 (LGPD)</a>'

EMAIL = 'origemconsultoriaambiental@gmail.com'

PAGINAS = [
    # ------------------------------------------------------------------ Licenciamento
    dict(
        arquivo='licenciamento-ambiental-rj.html', prioridade='0.9',
        titulo='Licenciamento ambiental no RJ: INEA, prefeitura ou IBAMA | Origem Consultoria Ambiental',
        descricao='Quem licencia cada atividade no Rio de Janeiro, os tipos de licença da Lei Geral do Licenciamento e como a Origem conduz o processo no INEA e nas prefeituras.',
        migalha='Licenciamento ambiental no RJ', sobre='Licenciamento ambiental', servico='Licenciamento ambiental',
        h1='Licenciamento ambiental no Rio de Janeiro: quem licencia, quais licenças e como começar',
        lead='Atividades que utilizam recursos ambientais ou podem causar poluição dependem, em regra, de licenciamento prévio. A Origem identifica o órgão competente, o tipo de licença e os estudos exigidos, e conduz o processo até a decisão do órgão.',
        msg='Olá, Origem Consultoria Ambiental. Gostaria de uma avaliação sobre o licenciamento ambiental da minha empresa.',
        resumo=[
            ('3 esferas', 'Prefeitura, INEA ou IBAMA, conforme o impacto e a localização da atividade.', 'Lei Complementar 140/2011, arts. 7º, 8º e 9º'),
            ('7 tipos', 'de licença na lei geral, entre eles a LAU, a LAC e a LOC.', 'Lei 15.190/2025, art. 5º'),
            ('Novo no RJ', 'O Decreto estadual 50.473/2026 adaptou o licenciamento estadual à lei geral.', 'Publicado em 16/09/2026'),
        ],
        corpo='''<h2>Quem licencia: prefeitura, INEA ou IBAMA</h2>
<p>A competência depende do impacto e da localização da atividade:</p>
<ul>
<li><strong>Prefeitura:</strong> atividades que causem ou possam causar impacto ambiental de âmbito local, conforme a tipologia definida pelo Conselho Estadual de Meio Ambiente, considerados o porte, o potencial poluidor e a natureza da atividade.<span class="ref">Lei Complementar 140/2011, art. 9º, XIV, "a"</span></li>
<li><strong>Estado (INEA):</strong> as demais atividades utilizadoras de recursos ambientais, efetiva ou potencialmente poluidoras, ressalvadas as competências da União e dos municípios.<span class="ref">Lei Complementar 140/2011, art. 8º, XIV</span></li>
<li><strong>União (IBAMA):</strong> os casos listados na lei complementar, como empreendimentos localizados ou desenvolvidos em dois ou mais estados, no mar territorial ou em terras indígenas.<span class="ref">Lei Complementar 140/2011, art. 7º, XIV</span></li>
</ul>
<p>Se o município não tiver órgão ambiental capacitado ou conselho de meio ambiente, o Estado exerce o licenciamento municipal até que eles sejam criados.<span class="ref">Lei Complementar 140/2011, art. 15, II</span></p>

<h2>Tipos de licença e documentos básicos</h2>
<p>A Lei Geral do Licenciamento Ambiental lista os tipos de licença e os documentos básicos de cada um:</p>
<div class="tabela-wrap"><table class="tabela">
<thead><tr><th scope="col">Licença</th><th scope="col">Documentos básicos</th></tr></thead>
<tbody>
<tr><th scope="row">Licença Prévia (LP)</th><td>Estudo de impacto ambiental (EIA) ou demais estudos ambientais, conforme termo de referência do órgão</td></tr>
<tr><th scope="row">Licença de Instalação (LI)</th><td>Plano Básico Ambiental (PBA), elementos do projeto de engenharia e relatório de cumprimento das condicionantes</td></tr>
<tr><th scope="row">Licença de Operação (LO)</th><td>Relatório de cumprimento das condicionantes ambientais</td></tr>
<tr><th scope="row">Licença Ambiental Única (LAU)</th><td>Relatório de Controle Ambiental (RCA), Plano de Controle Ambiental (PCA) e elementos técnicos da atividade</td></tr>
<tr><th scope="row">Licença por Adesão e Compromisso (LAC)</th><td>Relatório de Caracterização do Empreendimento (RCE)</td></tr>
<tr><th scope="row">Licença de Operação Corretiva (LOC)</th><td>RCA e PCA, no procedimento de regularização</td></tr>
<tr><th scope="row">Licença Ambiental Especial (LAE)</th><td>EIA ou demais estudos, conforme termo de referência, para atividades consideradas estratégicas</td></tr>
</tbody></table></div>
<p><small>Lei 15.190/2025, art. 5º, caput e § 1º.</small></p>
<p>No Estado do Rio de Janeiro, o Decreto estadual 50.473/2026 também prevê a Licença de Instalação e de Operação (LIO), que reúne instalação e operação numa licença só, e a implantação gradual da LAC por tipo de atividade, conforme normas do INEA.</p>

<h2>Como a Origem conduz o licenciamento</h2>
<ol class="pg-passos">
<li><strong>Enquadramento</strong>Atividade, porte, potencial poluidor, localização e órgão competente.</li>
<li><strong>Documentos e estudos</strong>Levantamento do que a empresa já tem e elaboração dos estudos exigidos para o tipo de licença.</li>
<li><strong>Requerimento</strong>Protocolo no sistema do órgão e resposta às exigências de complementação.</li>
<li><strong>Depois da licença</strong>Controle das condicionantes e dos prazos de validade e de renovação.</li>
</ol>

<h2>Pontos de atenção</h2>
<ul>
<li>Instalar ou fazer funcionar atividade potencialmente poluidora sem licença, em desacordo com a licença ou sem atender às condicionantes é infração administrativa.<span class="ref">Decreto 6.514/2008, art. 66 e parágrafo único, II</span></li>
<li>Fazer funcionar estabelecimento potencialmente poluidor sem licença também é crime ambiental.<span class="ref">Lei 9.605/1998, art. 60</span></li>
<li>Alterações na operação que não aumentem os impactos avaliados a ponto de mudar o enquadramento independem de manifestação do órgão, desde que comunicadas com pelo menos 30 dias de antecedência.<span class="ref">Lei 15.190/2025, art. 5º, § 5º</span></li>
<li>As exigências de complementação devem ser comunicadas de uma só vez, salvo fatos novos, e suspendem o prazo de análise até serem atendidas por completo.<span class="ref">Lei Complementar 140/2011, art. 14, §§ 1º e 2º</span></li>
</ul>''',
        faq=[
            ('Toda atividade precisa de licença ambiental?', 'Não. Dependem de licenciamento prévio, em regra, as atividades que utilizam recursos ambientais ou podem causar poluição ou degradação (Lei 6.938/1981, art. 10). O enquadramento considera o tipo de atividade, o porte e o potencial poluidor, conforme as normas do órgão competente.'),
            ('A licença é do INEA ou da prefeitura?', 'Depende do impacto. Atividades de impacto local, conforme a tipologia estadual, são licenciadas pela prefeitura que tenha órgão ambiental capacitado e conselho de meio ambiente; as demais, em regra, pelo INEA (Lei Complementar 140/2011, arts. 8º, 9º e 15). A Origem confirma o enquadramento caso a caso.'),
            ('Se o órgão não responder no prazo, a licença está concedida?', 'Não. O decurso do prazo sem a emissão da licença não equivale a licença tácita nem autoriza a atividade; ele abre a atuação supletiva de outro ente (Lei Complementar 140/2011, art. 14, § 3º).'),
        ],
        fontes=[LC140 + ', arts. 7º, 8º, 9º, 14 e 15.', L15190 + ', art. 5º.', L6938 + ', art. 10.', D6514 + ', art. 66.', L9605 + ', art. 60 (redação da Lei 15.190/2025).', DRJ + '.'],
    ),
    # ------------------------------------------------------------------ Renovação
    dict(
        arquivo='renovacao-de-licenca-ambiental.html', prioridade='0.9',
        titulo='Renovação de licença ambiental: prazo de 120 dias e renovação automática | Origem',
        descricao='Pedida com pelo menos 120 dias de antecedência, a renovação mantém a licença ambiental válida até a decisão do órgão. Veja quando cabe a renovação automática e como a Origem controla os prazos.',
        migalha='Renovação de licença ambiental', sobre='Renovação e condicionantes', servico='Renovação de licença ambiental',
        h1='Renovação de licença ambiental: o prazo de 120 dias que protege a sua operação',
        lead='Quem pede a renovação com pelo menos 120 dias de antecedência do vencimento mantém a licença válida até a decisão do órgão. Quem perde esse prazo não tem a prorrogação automática.',
        msg='Olá, Origem Consultoria Ambiental. Gostaria de uma avaliação sobre a renovação da licença ambiental da minha empresa.',
        resumo=[
            ('120 dias', 'de antecedência mínima para pedir a renovação e manter a licença válida até a decisão.', 'Lei 15.190/2025, art. 7º; LC 140/2011, art. 14, § 4º'),
            ('Automática', 'para baixo ou médio potencial poluidor e pequeno ou médio porte, quando o órgão a adotar.', 'Lei 15.190/2025, art. 7º, § 4º'),
            ('Condicionantes', 'não atendidas sujeitam a empresa às mesmas multas de quem opera sem licença.', 'Decreto 6.514/2008, art. 66, parágrafo único, II'),
        ],
        corpo='''<h2>A regra dos 120 dias</h2>
<p>Quando a renovação é requerida com antecedência mínima de 120 dias da expiração do prazo de validade fixado na licença, esse prazo fica automaticamente prorrogado até a manifestação definitiva do órgão ambiental.<span class="ref">Lei 15.190/2025, art. 7º, caput; Lei Complementar 140/2011, art. 14, § 4º</span></p>
<p>Quem perde esse prazo não tem a prorrogação automática: se a licença vencer antes da decisão, a atividade fica sem licença válida. Funcionar sem licença, em desacordo com ela ou sem atender às condicionantes sujeita a empresa a auto de infração.<span class="ref">Decreto 6.514/2008, art. 66</span></p>
<div class="pg-destaque"><p><strong>Na prática:</strong> a Origem programa o protocolo com folga, meses antes do limite, para reunir documentos e relatórios sem correr contra o prazo.</p></div>

<h2>Quando cabe a renovação automática</h2>
<p>A lei geral permite que o órgão licenciador, por ato próprio, renove automaticamente, por igual período, a licença de atividade de baixo ou médio potencial poluidor e de pequeno ou médio porte, a partir de declaração eletrônica do empreendedor que ateste, ao mesmo tempo:</p>
<ul class="lista-ok">
<li>que não mudaram as características e o porte da atividade;</li>
<li>que não mudou a legislação ambiental aplicável à atividade;</li>
<li>que as condicionantes foram cumpridas ou estão sendo cumpridas conforme o cronograma aprovado.</li>
</ul>
<p>O atesto das condicionantes deve vir acompanhado de relatório comprobatório assinado por profissional habilitado.<span class="ref">Lei 15.190/2025, art. 7º, §§ 4º e 6º</span></p>
<p>No Rio de Janeiro, o Decreto estadual 50.473/2026 prevê a renovação automática para atividades de baixo e médio impacto, nas hipóteses que o INEA definir. Como a declaração é feita pelo próprio empreendedor, o relatório técnico das condicionantes é a base de uma renovação segura.</p>

<h2>O que a Origem faz na renovação</h2>
<ol class="pg-passos">
<li><strong>Calendário de prazos</strong>Vencimento de cada licença, data-limite dos 120 dias e prazos das condicionantes.</li>
<li><strong>Relatório de condicionantes</strong>Levantamento do que foi cumprido, com relatório técnico assinado por profissional habilitado.</li>
<li><strong>Pedido de renovação</strong>Protocolo no órgão, pelo rito comum ou pela renovação automática, quando cabível.</li>
<li><strong>Acompanhamento</strong>Resposta a exigências e comunicação de cada movimentação até a decisão.</li>
</ol>
<div class="pg-destaque"><p><strong>Acompanhamento contínuo.</strong> Para empresas com mais de uma licença, cadastro no IBAMA ou controle de resíduos, a Origem acompanha prazos e condicionantes de forma contínua, com relatório periódico ao cliente.</p></div>''',
        faq=[
            ('Com que antecedência devo pedir a renovação?', 'Com pelo menos 120 dias antes do vencimento fixado na licença. Assim, a validade fica prorrogada até a decisão do órgão (Lei 15.190/2025, art. 7º; Lei Complementar 140/2011, art. 14, § 4º).'),
            ('A renovação automática vale para a minha empresa?', 'Só para atividade de baixo ou médio potencial poluidor e de pequeno ou médio porte, quando o órgão licenciador adotar a medida por ato próprio, e desde que não tenham mudado a atividade e a legislação aplicável e que as condicionantes estejam em dia (Lei 15.190/2025, art. 7º, § 4º).'),
            ('A licença venceu. E agora?', 'Sem licença válida, a atividade fica sujeita a autuação (Decreto 6.514/2008, art. 66). É preciso definir com o órgão o caminho de regularização: em regra, o licenciamento comum da atividade ou, por decisão justificada do órgão, a Licença de Operação Corretiva (Lei 15.190/2025, art. 26, § 9º).'),
        ],
        fontes=[L15190 + ', arts. 7º e 26.', LC140 + ', art. 14, § 4º.', D6514 + ', art. 66.', DRJ + '.'],
    ),
    # ------------------------------------------------------------------ LOC
    dict(
        arquivo='licenca-de-operacao-corretiva.html', prioridade='0.8',
        titulo='Licença de Operação Corretiva (LOC) no RJ: regularização de atividade que já operava sem licença | Origem',
        descricao='A LOC regulariza a atividade que já operava sem licença ambiental na data de corte (08/08/2025 na lei geral; 08/12/2025 no licenciamento estadual do RJ). Veja o que preveem a Lei 15.190/2025 e o Decreto estadual 50.473/2026.',
        migalha='Regularização: LOC', sobre='Regularização', servico='Licenciamento ambiental corretivo (LOC)',
        h1='Licença de Operação Corretiva (LOC): regularização de atividades que já operavam sem licença',
        lead='A Lei Geral do Licenciamento criou a LOC para regularizar atividades que, na data da sua publicação (08/08/2025), já operavam sem licença válida. No Rio de Janeiro, o Decreto estadual 50.473/2026 prevê a LOC no licenciamento estadual para empreendimentos que já operavam sem licença em 08/12/2025. As demais atividades seguem o licenciamento comum.',
        msg='Olá, Origem Consultoria Ambiental. Gostaria de avaliar a regularização ambiental da minha empresa.',
        resumo=[
            ('LOC', 'licença do licenciamento corretivo, com Relatório e Plano de Controle Ambiental.', 'Lei 15.190/2025, arts. 5º e 26'),
            ('Espontâneo', 'Nas hipóteses do caput do art. 26, o pedido espontâneo, com todas as exigências cumpridas, extingue a punibilidade do crime de funcionar sem licença. Não vale no caso do § 9º.', 'Lei 15.190/2025, art. 26, §§ 5º e 9º'),
            ('No RJ', 'para empreendimentos que já operavam sem licença em 08/12/2025, por pedido espontâneo.', 'Decreto estadual 50.473/2026'),
        ],
        corpo='''<h2>O que é o licenciamento corretivo</h2>
<p>O licenciamento corretivo regulariza a atividade ou o empreendimento que, na data de publicação da Lei Geral do Licenciamento, operava sem licença ambiental válida. Ele ocorre pela expedição da Licença de Operação Corretiva (LOC), com base em Relatório de Controle Ambiental (RCA) e Plano de Controle Ambiental (PCA).<span class="ref">Lei 15.190/2025, art. 5º, VI e § 1º, VI, e art. 26</span></p>
<ul>
<li>Pode ser feito por adesão e compromisso, quando cabível; se não for, firma-se termo de compromisso com o órgão antes da emissão da LOC.<span class="ref">Lei 15.190/2025, art. 26, §§ 1º a 3º</span></li>
<li>Se a operação começou quando a lei já exigia licença, o órgão define medidas compensatórias pelos impactos causados pela falta de licença, se houver.<span class="ref">Lei 15.190/2025, art. 26, § 4º</span></li>
<li>Durante a vigência da LOC, a empresa deve pedir a Licença de Operação nos prazos definidos pelo órgão.<span class="ref">Lei 15.190/2025, art. 26, § 10</span></li>
<li>Se a regularização for inviável, o órgão determina o descomissionamento ou outra medida cabível e a recuperação da área.<span class="ref">Lei 15.190/2025, art. 26, § 7º</span></li>
</ul>

<h2>Por que o pedido espontâneo importa</h2>
<p>Quando a LOC é solicitada espontaneamente, o cumprimento de todas as exigências necessárias à sua expedição extingue a punibilidade do crime de fazer funcionar atividade sem licença (Lei 9.605/1998, art. 60). Durante a vigência do termo de compromisso, ficam suspensos eventuais processos, cumprimentos de pena e prazos prescricionais.<span class="ref">Lei 15.190/2025, art. 26, § 5º</span></p>
<p>Atividades que funcionam sem licença e não se enquadram nessa regra seguem o licenciamento comum da sua tipologia, salvo decisão justificada do órgão que admita a LOC; nesse caso, o efeito penal acima não se aplica.<span class="ref">Lei 15.190/2025, art. 26, § 9º</span></p>
<p class="nota">Efeitos penais devem ser avaliados com advogado. A Origem conduz a parte técnica da regularização.</p>

<h2>No Estado do Rio de Janeiro</h2>
<p>O Decreto estadual 50.473/2026, publicado em 16/09/2026, adaptou o licenciamento estadual à lei geral. Entre as mudanças, prevê a LOC como caminho para regularizar, por pedido espontâneo, empreendimentos que já operavam sem licença em 08/12/2025. A aplicação depende da atividade, do porte e das normas do INEA.</p>

<h2>Como a Origem conduz a regularização</h2>
<ol class="pg-passos">
<li><strong>Diagnóstico</strong>Situação da atividade, histórico de licenças e autos, e órgão competente.</li>
<li><strong>Caminho</strong>Definição entre licenciamento corretivo (LOC) e licenciamento comum, conforme o enquadramento.</li>
<li><strong>RCA e PCA</strong>Elaboração dos estudos e do cronograma de adequação.</li>
<li><strong>Protocolo e compromisso</strong>Pedido ao órgão, termo de compromisso quando exigido e controle das condicionantes.</li>
</ol>''',
        faq=[
            ('Minha empresa nunca teve licença. Ainda dá para regularizar?', 'Em muitos casos, sim: pela LOC, se a atividade já operava sem licença na data de corte e se enquadrar no licenciamento corretivo, ou pelo licenciamento comum. A viabilidade depende da atividade, da localização e das normas aplicáveis (Lei 15.190/2025, art. 26).'),
            ('A LOC substitui a Licença de Operação?', 'Não de forma definitiva. Durante a vigência da LOC, o empreendedor deve solicitar a Licença de Operação conforme os prazos e os procedimentos do órgão (Lei 15.190/2025, art. 26, § 10).'),
        ],
        fontes=[L15190 + ', arts. 5º e 26 (o art. 26 tem parágrafos restabelecidos pela derrubada de vetos; texto conferido no normas.leg.br e no compilado do Planalto).', L9605 + ', art. 60.', DRJ + '.'],
    ),
    # ------------------------------------------------------------------ CTF / RAPP
    dict(
        arquivo='ctf-rapp-ibama.html', prioridade='0.8',
        titulo='CTF e RAPP do IBAMA: relatório anual até 31 de março | Origem Consultoria Ambiental',
        descricao='Quem exerce atividade potencialmente poluidora deve manter o Cadastro Técnico Federal do IBAMA e entregar o relatório anual até 31 de março. Veja prazos, multa e como a Origem cuida do cadastro.',
        migalha='CTF e RAPP do IBAMA', sobre='Cadastros e relatórios', servico='Cadastro Técnico Federal e RAPP',
        h1='Cadastro Técnico Federal (CTF) e RAPP do IBAMA: as obrigações anuais da sua empresa',
        lead='Empresas que exercem atividades potencialmente poluidoras ou utilizadoras de recursos ambientais devem manter o Cadastro Técnico Federal em dia e entregar o relatório anual de atividades até 31 de março.',
        msg='Olá, Origem Consultoria Ambiental. Gostaria de ajuda com o Cadastro Técnico Federal (CTF) e o RAPP da minha empresa.',
        resumo=[
            ('31/03', 'prazo anual de entrega do relatório das atividades do ano anterior.', 'Lei 6.938/1981, art. 17-C, § 1º'),
            ('20%', 'da TCFA devida: multa por não entregar o relatório.', 'Lei 6.938/1981, art. 17-C, § 2º'),
            ('Trimestral', 'A TCFA é devida no último dia útil de cada trimestre e deve ser recolhida até o 5º dia útil do mês seguinte.', 'Lei 6.938/1981, art. 17-G'),
        ],
        corpo='''<h2>O que é o CTF</h2>
<p>O Cadastro Técnico Federal de Atividades Potencialmente Poluidoras ou Utilizadoras de Recursos Ambientais, administrado pelo IBAMA, é de registro obrigatório para pessoas físicas ou jurídicas que se dedicam a atividades potencialmente poluidoras, à extração, produção, transporte e comercialização de produtos potencialmente perigosos ao meio ambiente, ou a produtos e subprodutos da fauna e da flora.<span class="ref">Lei 6.938/1981, art. 17, II</span></p>
<p>O cadastro federal é uma obrigação própria: a licença ambiental estadual ou municipal não o substitui.</p>

<h2>O relatório anual (RAPP)</h2>
<p>Quem é contribuinte da Taxa de Controle e Fiscalização Ambiental (TCFA), isto é, quem exerce as atividades do Anexo VIII da Lei 6.938/1981, deve entregar até 31 de março de cada ano o relatório das atividades exercidas no ano anterior, no modelo definido pelo IBAMA, conhecido como RAPP.<span class="ref">Lei 6.938/1981, art. 17-C, caput e § 1º</span></p>
<p>Deixar de entregar o relatório sujeita a empresa a multa equivalente a 20% da TCFA devida, sem prejuízo da cobrança da própria taxa.<span class="ref">Lei 6.938/1981, art. 17-C, § 2º</span></p>

<h2>TCFA: a taxa trimestral</h2>
<p>A TCFA é devida no último dia útil de cada trimestre do ano civil, nos valores do Anexo IX da Lei 6.938/1981, e deve ser recolhida até o quinto dia útil do mês seguinte.<span class="ref">Lei 6.938/1981, art. 17-G</span></p>

<h2>O que a Origem faz</h2>
<ol class="pg-passos">
<li><strong>Enquadramento</strong>Conferência das atividades da empresa nas categorias do cadastro.</li>
<li><strong>Inscrição ou correção</strong>Inscrição no CTF ou ajuste de atividades declaradas de forma incorreta.</li>
<li><strong>Relatório anual</strong>Levantamento dos dados do ano anterior e entrega até 31 de março.</li>
<li><strong>Calendário</strong>Lembretes da TCFA e do relatório, junto com o controle de licenças e condicionantes.</li>
</ol>''',
        faq=[
            ('Até quando devo entregar o relatório anual?', 'Até 31 de março de cada ano, com as atividades do ano anterior (Lei 6.938/1981, art. 17-C, § 1º).'),
            ('Minha empresa tem licença do INEA. Ainda precisa do CTF?', 'Sim, se exercer atividade sujeita ao cadastro. A obrigação de registro no CTF decorre da atividade (Lei 6.938/1981, art. 17, II) e não é substituída pela licença estadual ou municipal.'),
        ],
        fontes=[L6938 + ', arts. 17, 17-C e 17-G.'],
    ),
    # ------------------------------------------------------------------ Autos
    dict(
        arquivo='auto-de-infracao-ambiental.html', prioridade='0.8',
        titulo='Auto de infração ambiental (IBAMA e INEA): prazos de defesa e recurso | Origem',
        descricao='Recebeu um auto de infração ambiental? Veja os prazos de defesa e de recurso no IBAMA e no INEA, a conversão de multa e o que a defesa técnica examina.',
        migalha='Autos de infração', sobre='Autos de infração e recursos', servico='Defesa técnica em auto de infração ambiental',
        h1='Auto de infração ambiental: prazos de defesa, recurso e conversão de multa',
        lead='O prazo de defesa começa a contar na ciência do auto. A Origem analisa o auto, reúne a documentação técnica e prepara a parte técnica da defesa e do recurso no IBAMA, no INEA e nos municípios.',
        msg='Olá, Origem Consultoria Ambiental. Recebi um auto de infração ambiental e gostaria de solicitar uma análise técnica.',
        rotulo='Solicitar análise do auto',
        resumo=[
            ('20 dias', 'para a defesa no IBAMA, contados da ciência do auto.', 'Lei 9.605/1998, art. 71, I'),
            ('15 dias', 'para a defesa no INEA, contados da intimação, em dias úteis.', 'Decreto estadual 46.619/2019, art. 60; Lei 3.467/2000, art. 28'),
            ('Até 60%', 'de desconto na conversão da multa federal pedida com a defesa.', 'Decreto 6.514/2008, arts. 142-A e 143'),
        ],
        corpo='''<h2>Auto de infração não é condenação</h2>
<p>O auto inicia o processo administrativo. A empresa autuada tem direito a defesa e a recurso, e a multa só se torna definitiva depois do julgamento. O valor indicado no auto não é dano nem valor pago.</p>

<h2>Prazos de defesa e recurso</h2>
<p>Os prazos dependem do órgão que lavrou o auto e contam a partir da ciência da autuação. Confira sempre o prazo indicado na própria notificação.</p>
{{TABELA_PRAZOS}}
<p class="nota">Quadro informativo, conferido em 06/11/2026; não substitui a análise do caso.</p>

<h2>O que a defesa técnica examina</h2>
<ul class="lista-ok">
<li>A descrição do fato e a identificação correta da empresa autuada (CNPJ e razão social).</li>
<li>As licenças, os cadastros e os documentos existentes na data da autuação.</li>
<li>Laudos e provas técnicas que esclareçam o fato.</li>
<li>As medidas de regularização que podem ser adotadas desde já.</li>
<li>Os pedidos de conversão da multa e de parcelamento, quando cabíveis.</li>
</ul>
<p>No processo administrativo federal (IBAMA), a empresa pode se defender por conta própria ou por quem indicar; a assistência de advogado é facultativa (Lei 9.784/1999, art. 3º, IV). No INEA e nos municípios valem as normas de processo de cada ente. A Origem cuida da parte técnica. Questões jurídicas, como o enquadramento legal, nulidades e prescrição, e eventual medida judicial ficam com advogado; se a empresa não tiver um, podemos indicar.</p>''',
        faq=[
            ('O prazo de defesa foi perdido. Ainda há providências possíveis?', 'Depende da fase do processo. Ainda pode haver alegações finais, recurso, pedido de conversão, parcelamento ou questões jurídicas como a prescrição (na esfera federal, Lei 9.873/1999). Recomenda-se examinar o processo: a parte técnica conosco e as questões jurídicas com advogado.'),
            ('É possível converter a multa em serviços ambientais?', 'Na esfera federal, a conversão da multa em serviços de preservação, melhoria e recuperação ambiental está prevista no Decreto 6.514/2008, com descontos maiores quando o pedido é feito junto com a defesa.'),
            ('Minha empresa aparece na consulta pública do IBAMA. O que isso significa?', 'Que o IBAMA publicou em dados abertos um auto em nome daquele CNPJ. Recomenda-se conferir o número do auto e a situação do processo. Eventual erro de dados também pode ser apontado na defesa.'),
        ],
        fontes=[
            '<a href="https://www2.camara.leg.br/legin/fed/decret/2023/decreto-11373-1-janeiro-2023-793607-publicacaooriginal-166723-pe.html" target="_blank" rel="noopener">Decreto 11.373/2023</a> (altera o ' + D6514 + ', arts. 142, 142-A e 143).',
            L9605 + ', art. 71; Lei 9.873/1999 e <a href="https://www.planalto.gov.br/ccivil_03/leis/l9784.htm" target="_blank" rel="noopener">Lei 9.784/1999</a>, art. 3º, IV (esfera federal).',
            '<a href="https://www.inea.rj.gov.br/wp-content/uploads/2025/04/SEI_75485419_Parecer_125.pdf" target="_blank" rel="noopener">Parecer INEA 125</a> (cita a Lei estadual 3.467/2000 e os Decretos estaduais 46.619/2019 e 48.690/2023).',
            '<a href="https://dadosabertos.ibama.gov.br/dataset/fiscalizacao-auto-de-infracao" target="_blank" rel="noopener">IBAMA Dados Abertos: autos de infração</a>.',
        ],
    ),
    # ------------------------------------------------------------------ Parceiros
    dict(
        arquivo='parceiros.html', prioridade='0.6',
        titulo='Parceria para escritórios de contabilidade e advocacia | Origem Consultoria Ambiental',
        descricao='Seu cliente precisa de licença ambiental, renovação, cadastro no IBAMA ou responder a um auto de infração? A Origem cuida da parte técnica e mantém o seu escritório informado.',
        migalha='Parceiros', sobre='Parcerias',
        h1='Parceria técnica para escritórios de contabilidade, advocacia e despachantes',
        lead='Quando um cliente do seu escritório precisa de licença ambiental, renovação, cadastro no IBAMA ou responder a um auto de infração, a Origem cuida da parte técnica e mantém você informado. Cada profissional atua na sua área.',
        msg='Olá, Origem Consultoria Ambiental. Sou de um escritório e gostaria de conhecer a parceria para o atendimento ambiental de clientes.',
        rotulo='Quero conhecer a parceria',
        resumo=[
            ('31/03', 'prazo anual do relatório do IBAMA (RAPP): um lembrete útil para a carteira do escritório.', 'Lei 6.938/1981, art. 17-C, § 1º'),
            ('120 dias', 'de antecedência para pedir a renovação da licença.', 'Lei 15.190/2025, art. 7º'),
            ('Sem custo', 'para o escritório parceiro.', 'A parceria não envolve cobrança nem comissão'),
        ],
        corpo='''<h2>Para quem é</h2>
<ul class="lista-ok">
<li>Escritórios de contabilidade, que acompanham a abertura, as alterações e as obrigações periódicas das empresas.</li>
<li>Escritórios de advocacia, que atendem empresas autuadas ou em processos administrativos ambientais.</li>
<li>Despachantes, associações e sindicatos empresariais.</li>
</ul>

<h2>Como funciona</h2>
<ol class="pg-passos">
<li><strong>Indicação</strong>Com a autorização do cliente, o escritório nos apresenta a demanda pelo WhatsApp ou por e-mail.</li>
<li><strong>Avaliação</strong>Avaliamos a situação e enviamos ao cliente proposta com escopo, prazo e valor.</li>
<li><strong>Execução</strong>Conduzimos a parte técnica junto ao INEA, às prefeituras e ao IBAMA.</li>
<li><strong>Retorno</strong>Com a autorização do cliente, informamos ao escritório o andamento e a conclusão.</li>
</ol>

<h2>O que o escritório parceiro recebe</h2>
<ul class="lista-ok">
<li>Atendimento técnico ao cliente indicado, com proposta clara de escopo, prazo e valor.</li>
<li>Retorno sobre o andamento, com autorização do cliente.</li>
<li>Calendário de obrigações ambientais (relatório anual do IBAMA até 31/03, renovação de licença com 120 dias de antecedência) para orientar a carteira.</li>
<li>Uma conversa técnica com a equipe do escritório para identificar clientes com obrigações ambientais.</li>
</ul>
<div class="pg-destaque"><p><strong>Divisão de papéis.</strong> A Origem é empresa de engenharia e consultoria ambiental: não presta serviços jurídicos nem contábeis. A parceria não envolve pagamento de comissão por indicação.</p></div>''',
        cta_tit='Vamos conversar sobre a parceria?',
        cta_txt='Conte qual é o perfil dos clientes do seu escritório. Preparamos um calendário de obrigações ambientais adequado a esse perfil.',
        fontes=[L6938 + ', art. 17-C.', L15190 + ', art. 7º.'],
    ),
    # ------------------------------------------------------------------ Privacidade
    dict(
        arquivo='privacidade.html', prioridade='0.3',
        titulo='Política de privacidade | Origem Consultoria Ambiental',
        descricao='Como a Origem Consultoria Ambiental trata dados pessoais: contato pelo site, contagem de visitas sem identificação, contato comercial com dados públicos de empresas e direitos do titular (LGPD).',
        migalha='Privacidade', sobre='LGPD',
        h1='Política de privacidade',
        lead='Explicamos aqui quais dados tratamos, para quê, com qual fundamento na Lei Geral de Proteção de Dados (Lei 13.709/2018) e como você exerce os seus direitos.',
        msg='Olá, Origem Consultoria Ambiental. Tenho uma solicitação sobre os meus dados pessoais (LGPD).',
        rotulo='Falar sobre meus dados',
        cta_tit='Dúvidas sobre os seus dados?',
        cta_txt='Escreva para ' + EMAIL + '. Respondemos às solicitações do titular nos prazos da LGPD.',
        corpo='''<p class="nota">Atualizada em 30/11/2026.</p>
<h2>Quem trata os dados</h2>
<p>A Origem Consultoria Ambiental<span id="priv-ident"></span> é a controladora dos dados descritos nesta página. Canal para assuntos de dados pessoais: <a href="mailto:''' + EMAIL + '''">''' + EMAIL + '''</a>.</p>

<h2>1. Quando você entra em contato</h2>
<p>Ao escrever pelo WhatsApp, por e-mail ou pelo formulário do site (que apenas abre o WhatsApp com a mensagem redigida), tratamos os dados que você envia, como nome, empresa, CNPJ, telefone e a descrição da demanda, para responder e, se for o caso, preparar proposta e prestar o serviço.</p>
<p><strong>Fundamento:</strong> procedimentos preliminares e execução de contrato, a pedido do titular (LGPD, art. 7º, V). Os dados digitados no formulário não ficam guardados no site: a mensagem só é enviada quando você a confirma no WhatsApp.</p>

<h2>2. Contagem de visitas, sem identificar o visitante</h2>
<p>O site conta visitas e cliques nos botões de contato, para sabermos quais páginas e canais funcionam. Gravamos apenas o tipo do evento (visita, clique no WhatsApp, no e-mail ou no telefone, envio do formulário), a página, a origem da visita (o site que trouxe o visitante ou o parâmetro de campanha do link), a campanha, se o aparelho é celular ou computador e o dia (sem a hora). A visita é contada uma vez por aba do navegador, na página de entrada.</p>
<p>A tabela da contagem não usa cookies e não guarda endereço IP, nome ou telefone. Como em qualquer site, o endereço IP e o tipo de navegador chegam aos nossos provedores (Netlify, Supabase e Google Fonts) e ficam por pouco tempo nos registros técnicos deles; não usamos esses registros para identificar visitantes e não cruzamos a contagem com a nossa lista de contatos. A origem e a campanha da visita, e a marca de que a visita já foi contada, ficam no armazenamento da própria aba do navegador (sessionStorage) só enquanto a aba estiver aberta. Se você pedir para não ser contado, essa escolha fica guardada no seu navegador (localStorage) até você apagar os dados do site. Não contamos a visita de quem ativou no navegador a opção "Não rastrear" ou o Global Privacy Control. Registros com mais de 400 dias são apagados automaticamente.</p>
<p><strong>Fundamento:</strong> legítimo interesse em medir o alcance do site, com dados mínimos (LGPD, art. 7º, IX, e art. 10).</p>
<div class="pg-opcao"><button type="button" class="btn btn-linha btn-sm" id="priv-desligar">Não contar minhas visitas neste navegador</button><button type="button" class="btn btn-linha btn-sm" id="priv-ligar" hidden>Voltar a contar minhas visitas</button><output id="priv-estado" aria-live="polite"></output></div>

<h2>3. Contato comercial com empresas, a partir de dados públicos</h2>
<p>Para oferecer serviços de regularização ambiental, a Origem consulta dados públicos de empresas: atos de fiscalização e de licenciamento divulgados por órgãos públicos (como os dados abertos do IBAMA, o Diário Eletrônico do INEA e os diários oficiais) e os dados do cadastro do CNPJ na Receita Federal (razão social, endereço, telefone, e-mail e quadro de sócios e administradores). Também consultamos os contatos que a própria empresa publica no seu site e, no Registro.br, se o domínio do site pertence à empresa. Quando conversamos com a empresa, anotamos o nome e o cargo de quem nos atendeu e os contatos que ela nos indicar.</p>
<p>Com esses dados, podemos ligar para a empresa ou enviar uma mensagem comercial por e-mail. Pelo WhatsApp, só escrevemos depois que a empresa autoriza ou quando ela nos procura primeiro.</p>
<ul>
<li><strong>Fundamento:</strong> legítimo interesse, para apoio e promoção das atividades da empresa (LGPD, art. 7º, IX, e art. 10, I), considerando a finalidade, a boa-fé e o interesse público que justificaram a divulgação desses dados (art. 7º, § 3º).</li>
<li><strong>Dados mínimos:</strong> o contato é feito pelos canais da empresa (cadastro do CNPJ, site da empresa ou contato indicado por ela) e a mensagem cita só o ato público que a motivou (art. 10, § 1º). O quadro de sócios serve apenas para sabermos quem responde pela empresa. Não usamos CPF: quando ele aparece em documento público, fica mascarado.</li>
<li><strong>MEI e empresário individual:</strong> nesses casos o contato pode identificar uma pessoa; usamos só o necessário para a mensagem comercial.</li>
<li><strong>Para não receber mensagens:</strong> responda "SAIR" ou escreva para o nosso e-mail. Registramos o pedido e não enviamos novas mensagens.</li>
<li><strong>Descarte:</strong> empresas descartadas na nossa triagem, ou que não responderem depois de três tentativas, ficam marcadas para não serem contatadas de novo.</li>
</ul>
<p>Uma autuação divulgada pelo órgão não significa condenação, e as nossas mensagens não afirmam irregularidade da empresa.</p>

<h2>4. Área restrita</h2>
<p>A área restrita do site é usada só pela equipe da Origem, com login individual. Os dados de trabalho ficam em banco de dados com acesso controlado por usuário.</p>

<h2>Com quem os dados são compartilhados</h2>
<p>Usamos fornecedores de tecnologia que tratam dados em nosso nome: Netlify (hospedagem do site), Supabase (banco de dados), Google (fontes do site e e-mail) e Meta (WhatsApp, quando você nos escreve por lá). Alguns desses fornecedores mantêm servidores fora do Brasil; nesses casos há transferência internacional de dados, sujeita às regras dos arts. 33 a 36 da LGPD. Não vendemos dados pessoais.</p>

<h2>Por quanto tempo guardamos</h2>
<ul>
<li>Conversas e dados de clientes: enquanto durar o atendimento e pelo prazo necessário para cumprir obrigações legais e exercer direitos.</li>
<li>Dados de contato comercial e oportunidades de negócio: até 12 meses depois do último contato, quando não houver negócio em andamento; a exclusão é feita na revisão mensal da equipe. Dos pedidos para não receber mensagens, guardamos só o necessário para respeitá-los (CNPJ e o telefone ou e-mail indicado).</li>
<li>Contagem de visitas: até cerca de 400 dias.</li>
</ul>

<h2>Seus direitos</h2>
<p>Você pode pedir, a qualquer momento: confirmação de que tratamos seus dados; acesso; correção; anonimização, bloqueio ou eliminação de dados desnecessários ou excessivos; portabilidade; informação sobre compartilhamento; e oposição ao tratamento (LGPD, art. 18). Basta escrever para <a href="mailto:''' + EMAIL + '''">''' + EMAIL + '''</a>. A declaração completa de confirmação ou de acesso é fornecida em até 15 dias do pedido (LGPD, art. 19, II).</p>
<p>Você também pode peticionar à Autoridade Nacional de Proteção de Dados (ANPD) (LGPD, art. 18, § 1º).</p>

<h2>Segurança</h2>
<p>Usamos login individual, regras de permissão no banco de dados e mascaramento de CPF. Se ocorrer incidente de segurança que possa acarretar risco ou dano relevante aos titulares, comunicaremos a ANPD e os titulares afetados (LGPD, art. 48).</p>''',
        fontes=[LGPD + ', arts. 7º, 10, 18, 19, 33 a 36 e 48.'],
        script='''<script>
(function () {
  var C = window.SITE_CONFIG || {}, M = window.OrigemMedicao;
  var id = document.getElementById('priv-ident'); if (id && C.cnpj) id.textContent = ', CNPJ ' + C.cnpj + ',';
  var d = document.getElementById('priv-desligar'), l = document.getElementById('priv-ligar'), o = document.getElementById('priv-estado');
  function mostra() { var off = M && M.desligada(); d.hidden = off; l.hidden = !off; o.textContent = off ? 'As suas visitas não são contadas neste navegador.' : ''; }
  if (!M) { d.hidden = true; return; }
  d.addEventListener('click', function () { M.desligar(); mostra(); });
  l.addEventListener('click', function () { M.ligar(); mostra(); });
  mostra();
})();
</script>''',
    ),
]
