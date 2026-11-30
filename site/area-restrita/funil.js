// Aba "Funil" (revisão estratégica de 30/11/2026).
// 1) Funil do Radar: quantas empresas autuadas passaram por cada etapa (conferência, contato, resposta, reunião, cliente).
// 2) Oportunidades de TODOS os canais (Radar, site, indicação de contador, Google, Sebrae...), com proposta, valor fechado,
//    contrato mensal, motivo da perda e próximo passo. Tabela oportunidades (supabase/11_funil_e_medicao.sql).
// 3) Medição do site: visitas e cliques contados sem identificar o visitante (tabela site_eventos, mesmo SQL).
// Nada aqui mexe nos dados da coleta. CPF digitado por engano sai mascarado.
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var sb = null, L = [], okOp = null, EV = [], okEv = null, ligado = false, carregando = false, editando = null, pre = null, aviso = '';
  var META_SEMANA = 20;   // abordagens por semana sugeridas na revisão de 30/11/2026 (dá para mudar no botão da meta)
  try { META_SEMANA = +localStorage.getItem('fn_meta') || META_SEMANA; } catch (e) {}

  var ETAPAS = [['novo', 'Novo'], ['contato', 'Em contato'], ['diagnostico', 'Diagnóstico'], ['proposta', 'Proposta enviada'], ['negociacao', 'Negociação'], ['fechado', 'Fechado'], ['perdido', 'Perdido']];
  var ORIGENS = [['radar', 'Radar (empresas autuadas)'], ['site', 'Site'], ['whatsapp_direto', 'WhatsApp direto'], ['indicacao_contador', 'Indicação de contador'], ['indicacao_advogado', 'Indicação de advogado'], ['indicacao_cliente', 'Indicação de cliente'], ['sebrae', 'Sebrae'], ['associacao', 'Associação ou sindicato'], ['google', 'Google'], ['evento', 'Evento ou palestra'], ['outro', 'Outro']];
  var MOTIVOS = [['preco', 'Preço'], ['sem_urgencia', 'Sem urgência'], ['ja_tem_consultoria', 'Já tem consultoria'], ['nao_precisa', 'Não precisa do serviço'], ['sem_resposta', 'Parou de responder'], ['fora_do_escopo', 'Fora do nosso escopo'], ['outro', 'Outro']];
  var SERVICOS = ['Licença ambiental nova', 'Renovação de licença', 'Regularização (Licença de Operação Corretiva)', 'Cadastro Técnico Federal e RAPP', 'Outorga de uso de água', 'Resíduos (PGRS e MTR)', 'Laudo ou PRAD', 'Defesa técnica de auto de infração', 'Acompanhamento mensal', 'Outro'];
  var NOME = function (lst) { var o = {}; lst.forEach(function (p) { o[p[0]] = p[1]; }); return o; };
  var N_ETAPA = NOME(ETAPAS), N_ORIGEM = NOME(ORIGENS), N_MOTIVO = NOME(MOTIVOS);
  var ABERTAS = ['novo', 'contato', 'diagnostico', 'proposta', 'negociacao'];

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function br(d) { d = String(d || '').slice(0, 10); var p = d.split('-'); return p.length === 3 ? p[2] + '/' + p[1] + '/' + p[0] : d; }
  function rs(v) { return v == null || v === '' ? '—' : 'R$ ' + Number(v).toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
  function pct(a, b) { return b ? Math.round(a / b * 100) + '%' : '—'; }
  function hoje() { var d = new Date(); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  function semAcento(s) { return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
  function cpfOk(c) { if (/^(\d)\1+$/.test(c)) return false; for (var n = 9; n <= 10; n++) { var s = 0; for (var i = 0; i < n; i++) s += +c[i] * (n + 1 - i); if ((s * 10) % 11 % 10 !== +c[n]) return false; } return true; }
  function masc(t) { return String(t == null ? '' : t).replace(/(^|[^\d./-])(\d{3})\.?(\d{3})\.?(\d{3})-?(\d{2})(?!\d|[./-]\d)/g, function (m, a, b, c, d, e) { return cpfOk(b + c + d + e) ? a + '[CPF omitido]' : m; }); }
  function cnpjOk(c) {
    c = String(c || '').replace(/\D/g, '');
    if (c.length !== 14 || /^(\d)\1+$/.test(c)) return false;
    function d(b, p) { var s = 0; for (var i = 0; i < p.length; i++) s += +b[i] * p[i]; var r = s % 11; return r < 2 ? 0 : 11 - r; }
    var p1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2];
    return d(c, p1) === +c[12] && d(c, [6].concat(p1)) === +c[13];
  }
  function fmtCnpj(c) { c = String(c || '').replace(/\D/g, ''); return c.length === 14 ? c.replace(/^(\d{2})(\d{3})(\d{3})(\d{4})(\d{2})$/, '$1.$2.$3/$4-$5') : c; }
  // "1.500,00", "1500", "R$ 1.500" -> 1500; vazio -> null; texto inválido -> NaN
  function valor(s) {
    s = String(s || '').replace(/R\$|\s/g, ''); if (!s) return null;
    if (s.indexOf(',') >= 0) s = s.replace(/\./g, '').replace(',', '.');
    else if (/^\d{1,3}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, '');
    var n = Number(s); return isNaN(n) || n < 0 ? NaN : Math.round(n * 100) / 100;
  }
  function opcoes(lst, sel, vazio) { return (vazio ? '<option value="">' + esc(vazio) + '</option>' : '') + lst.map(function (p) { return '<option value="' + esc(p[0]) + '"' + (p[0] === sel ? ' selected' : '') + '>' + esc(p[1]) + '</option>'; }).join(''); }
  function faltaTabela(err) { return !!err && (err.code === '42P01' || err.code === 'PGRST205' || /does not exist|schema cache/i.test(err.message || '')); }

  // ---------- Carregar ----------
  function carregar() {
    if (carregando || !sb) return; carregando = true;
    $('fn-info').textContent = 'Carregando…';
    var desde = new Date(Date.now() - 90 * 864e5).toISOString();
    Promise.all([
      sb.from('oportunidades').select('*').order('criado_em', { ascending: false }).range(0, 1999),
      sb.from('site_eventos').select('criado_em,tipo,pagina,origem,campanha,dispositivo').gte('criado_em', desde).order('criado_em', { ascending: false }).range(0, 9999)
    ]).then(function (r) {
      carregando = false; $('fn-info').textContent = '';
      if (r[0].error) { okOp = false; aviso = faltaTabela(r[0].error) ? 'sql' : r[0].error.message; } else { okOp = true; L = r[0].data; }
      if (r[1].error) { okEv = false; } else { okEv = true; EV = r[1].data; }
      render();
      if (pre && okOp) { var p = pre; pre = null; nova(p); }
    }, function (e) { carregando = false; $('fn-info').textContent = 'Erro ao carregar: ' + (e && e.message || e); });
  }

  // ---------- Funil do Radar (dados que o painel já carregou) ----------
  function radar() {
    var P = window.PainelDados ? window.PainelDados() : null;
    if (!P) return '<p class="nota">Os dados do Radar aparecem depois que o painel carrega.</p>';
    var l = P.lista, tem = function (x, sts) { return x.contatos.some(function (c) { return sts.indexOf(c.status) >= 0; }); };
    var et = [
      ['Empresas no painel', l.length, 'autuadas pelo IBAMA, INEA ou diário oficial (já sem baixadas e órgãos públicos)'],
      ['Conferidas', l.filter(function (x) { return x.tri === 'aprovado' || x.tri === 'reprovado'; }).length, '✓ ou ✕ na Conferência'],
      ['Aprovadas', l.filter(function (x) { return x.tri === 'aprovado'; }).length, 'marcadas para contato'],
      ['Contatadas', l.filter(function (x) { return tem(x, ['contatado', 'respondeu', 'reuniao', 'cliente', 'sem_interesse']); }).length, 'ao menos uma mensagem ou ligação registrada'],
      ['Responderam', l.filter(function (x) { return tem(x, ['respondeu', 'reuniao', 'cliente', 'sem_interesse']); }).length, 'inclui quem disse não ter interesse'],
      ['Reunião', l.filter(function (x) { return tem(x, ['reuniao', 'cliente']); }).length, 'reunião marcada'],
      ['Clientes', l.filter(function (x) { return tem(x, ['cliente']); }).length, 'viraram cliente']
    ];
    var max = Math.max(1, et[0][1]);
    var barras = et.map(function (e, i) {
      var ant = i ? et[i - 1][1] : null;
      return '<div class="fn-barra"><span class="fn-b-nome">' + esc(e[0]) + '<small>' + esc(e[2]) + '</small></span>' +
        '<span class="fn-b-trilho"><i style="width:' + Math.max(e[1] ? 3 : 0, e[1] / max * 100) + '%"></i></span>' +
        '<span class="fn-b-num">' + e[1] + (i ? '<small>' + pct(e[1], ant) + ' da etapa anterior</small>' : '') + '</span></div>';
    }).join('');
    // atividade da semana: registros de contato nos últimos 7 dias
    var lim = Date.now() - 7 * 864e5, sem = [], canais = {};
    l.forEach(function (x) { x.contatos.forEach(function (c) { if (c.status === 'contatado' && new Date(c.criado_em).getTime() >= lim) { sem.push(c); canais[c.canal || 'Outro'] = (canais[c.canal || 'Outro'] || 0) + 1; } }); });
    var emp = new Set(sem.map(function (c) { return c.cnpj; })).size;
    var ult = null; l.forEach(function (x) { x.contatos.forEach(function (c) { if (!ult || c.criado_em > ult) ult = c.criado_em; }); });
    var diasSem = ult ? Math.floor((Date.now() - new Date(ult).getTime()) / 864e5) : null;
    return '<div class="fn-barras">' + barras + '</div>' +
      '<div class="fn-semana' + (sem.length >= META_SEMANA ? ' fn-ok' : '') + '"><strong>Últimos 7 dias:</strong> ' + sem.length + ' abordagem(ns) registrada(s) em ' + emp + ' empresa(s)' +
      (sem.length ? ' (' + Object.keys(canais).map(function (k) { return esc(k) + ' ' + canais[k]; }).join(', ') + ')' : '') +
      '. Meta: ' + META_SEMANA + ' por semana <button type="button" class="btn btn-linha btn-xs" data-fn-meta>mudar</button>' +
      (diasSem != null && diasSem >= 3 ? '<br><span class="fn-alerta">Último registro de contato há ' + diasSem + ' dias.</span>' : '') + '</div>';
  }

  // ---------- Oportunidades ----------
  function kpis() {
    var mes = hoje().slice(0, 7), ab = L.filter(function (o) { return ABERTAS.indexOf(o.etapa) >= 0; });
    var prop = L.filter(function (o) { return o.etapa === 'proposta' || o.etapa === 'negociacao'; });
    var fech = L.filter(function (o) { return o.etapa === 'fechado'; }), perd = L.filter(function (o) { return o.etapa === 'perdido'; });
    var fechMes = fech.filter(function (o) { return String(o.fechado_em || '').slice(0, 7) === mes; });
    var soma = function (l, k) { return l.reduce(function (s, o) { return s + (Number(o[k]) || 0); }, 0); };
    var comValor = fech.filter(function (o) { return o.valor_fechado != null; });
    var mensal = soma(fech.filter(function (o) { return o.recorrente; }), 'valor_mensal');
    var k = [
      ['Abertas', ab.length, ''],
      ['Em proposta', prop.length, rs(soma(prop, 'valor_proposta')) + ' propostos'],
      ['Fechadas no mês', fechMes.length, rs(soma(fechMes, 'valor_fechado'))],
      ['Taxa de fechamento', pct(fech.length, fech.length + perd.length), fech.length + ' fechada(s), ' + perd.length + ' perdida(s)'],
      ['Ticket médio', comValor.length ? rs(soma(comValor, 'valor_fechado') / comValor.length) : '—', comValor.length + ' contrato(s) com valor'],
      ['Receita mensal contratada', rs(mensal), 'planos de acompanhamento ativos']
    ];
    return '<div class="fn-kpis">' + k.map(function (x) { return '<div><span class="fn-kpi">' + esc(x[1]) + '</span><span class="fn-kpi-l">' + esc(x[0]) + '</span>' + (x[2] ? '<small>' + esc(x[2]) + '</small>' : '') + '</div>'; }).join('') + '</div>';
  }
  function porOrigem() {
    if (!L.length) return '';
    var g = {};
    L.forEach(function (o) {
      var k = o.origem || 'outro'; g[k] = g[k] || { n: 0, f: 0, p: 0, v: 0 };
      g[k].n++; if (o.etapa === 'fechado') { g[k].f++; g[k].v += Number(o.valor_fechado) || 0; } if (o.etapa === 'perdido') g[k].p++;
    });
    var ks = Object.keys(g).sort(function (a, b) { return g[b].v - g[a].v || g[b].n - g[a].n; });
    return '<h3>De onde vêm os clientes</h3><div class="tabela-wrap"><table class="tabela p-tabela fn-tab"><thead><tr><th>Origem</th><th>Oportunidades</th><th>Fechadas</th><th>Perdidas</th><th>Taxa</th><th>Valor fechado</th></tr></thead><tbody>' +
      ks.map(function (k) { var x = g[k]; return '<tr><td data-l="Origem"><strong>' + esc(N_ORIGEM[k] || k) + '</strong></td><td data-l="Oportunidades">' + x.n + '</td><td data-l="Fechadas">' + x.f + '</td><td data-l="Perdidas">' + x.p + '</td><td data-l="Taxa">' + pct(x.f, x.f + x.p) + '</td><td data-l="Valor fechado">' + rs(x.v) + '</td></tr>'; }).join('') +
      '</tbody></table></div>';
  }
  function proximos() {
    var l = L.filter(function (o) { return ABERTAS.indexOf(o.etapa) >= 0 && o.proximo_em; }).sort(function (a, b) { return a.proximo_em < b.proximo_em ? -1 : 1; }).slice(0, 8);
    var semPasso = L.filter(function (o) { return ABERTAS.indexOf(o.etapa) >= 0 && !o.proximo_em; }).length;
    if (!l.length && !semPasso) return '';
    var h = hoje();
    return '<h3>Próximos passos</h3><ul class="fn-passos">' + l.map(function (o) {
      var atraso = o.proximo_em < h;
      return '<li class="' + (atraso ? 'fn-atraso' : '') + '"><span>' + esc(br(o.proximo_em)) + (atraso ? ' · atrasado' : o.proximo_em === h ? ' · hoje' : '') + '</span> <strong>' + esc(o.empresa) + '</strong> · ' + esc(masc(o.proximo_passo || N_ETAPA[o.etapa])) + ' <button type="button" class="btn btn-linha btn-xs" data-fn-ed="' + esc(o.id) + '">Abrir</button></li>';
    }).join('') + '</ul>' + (semPasso ? '<p class="nota">' + semPasso + ' oportunidade(s) aberta(s) sem data de próximo passo.</p>' : '');
  }
  function cartao(o) {
    var et = '<span class="fn-et fn-et-' + esc(o.etapa) + '">' + esc(N_ETAPA[o.etapa] || o.etapa) + '</span>';
    var val = o.etapa === 'fechado' ? 'Fechado: ' + rs(o.valor_fechado) + (o.recorrente ? ' + ' + rs(o.valor_mensal) + '/mês' : '') + (o.fechado_em ? ' em ' + br(o.fechado_em) : '')
      : o.valor_proposta != null ? 'Proposta: ' + rs(o.valor_proposta) + (o.recorrente && o.valor_mensal != null ? ' + ' + rs(o.valor_mensal) + '/mês' : '') : '';
    return '<article class="card-f fn-card" data-fn-id="' + esc(o.id) + '">' +
      '<div class="selos-l">' + et + '<span class="selo">' + esc(N_ORIGEM[o.origem] || o.origem) + (o.origem_detalhe ? ': ' + esc(masc(o.origem_detalhe)) : '') + '</span></div>' +
      '<h3>' + esc(o.empresa) + '</h3>' +
      '<div class="cf-meta">' + [o.cnpj, o.municipio, o.servico].filter(Boolean).map(esc).join(' · ') + '</div>' +
      (o.contato_nome || o.contato_tel || o.contato_email ? '<div class="cf-meta">' + [masc(o.contato_nome), o.contato_tel, o.contato_email].filter(Boolean).map(esc).join(' · ') + '</div>' : '') +
      (val ? '<div class="cf-meta"><strong>' + esc(val) + '</strong></div>' : '') +
      (o.etapa === 'perdido' ? '<div class="cf-mot">Perdida: ' + esc(N_MOTIVO[o.motivo_perda] || 'motivo não informado') + '</div>' : '') +
      (o.proximo_passo || o.proximo_em ? '<div class="cf-mot">Próximo passo: ' + esc(masc(o.proximo_passo || '')) + (o.proximo_em ? ' (' + esc(br(o.proximo_em)) + ')' : '') + '</div>' : '') +
      (o.notas ? '<div class="cf-meta">📝 ' + esc(masc(String(o.notas).slice(0, 160))) + (String(o.notas).length > 160 ? '…' : '') + '</div>' : '') +
      '<div class="cf-acoes"><button type="button" class="btn btn-linha btn-sm" data-fn-ed="' + esc(o.id) + '">Editar</button>' +
      (o.contato_tel && /\d{10,11}/.test(String(o.contato_tel).replace(/\D/g, '')) ? '<a class="btn btn-linha btn-sm" href="tel:+55' + esc(String(o.contato_tel).replace(/\D/g, '').slice(-11)) + '">Ligar</a>' : '') +
      '</div></article>';
  }
  function lista() {
    var f = $('fn-f-etapa').value, og = $('fn-f-origem').value, q = semAcento($('fn-f-q').value).trim();
    var l = L.filter(function (o) {
      if (f === 'abertas' && ABERTAS.indexOf(o.etapa) < 0) return false;
      if (f && f !== 'abertas' && o.etapa !== f) return false;
      if (og && o.origem !== og) return false;
      if (q && semAcento([o.empresa, o.cnpj, String(o.cnpj || '').replace(/\D/g, ''), o.contato_nome, o.municipio, o.servico, o.origem_detalhe].join(' ')).indexOf(q) < 0) return false;
      return true;
    }).sort(function (a, b) {
      var ia = ETAPAS.findIndex(function (e) { return e[0] === a.etapa; }), ib = ETAPAS.findIndex(function (e) { return e[0] === b.etapa; });
      return ib - ia || (String(a.criado_em) < String(b.criado_em) ? 1 : -1);
    });
    $('fn-l-info').textContent = l.length + ' oportunidade(s)';
    $('fn-cards').innerHTML = l.map(cartao).join('') || '<p class="conf-vazia">Nenhuma oportunidade com esse filtro.' + (L.length ? '' : '<br>Cadastre aqui todo cliente em potencial, venha de onde vier: Radar, site, indicação de contador, Google.') + '</p>';
  }

  // ---------- Formulário ----------
  function form(o) {
    o = o || {};
    var novo = o.id == null;
    return '<form class="g-form fn-form" id="fn-form" novalidate>' +
      '<h3>' + (novo ? 'Nova oportunidade' : 'Editar oportunidade') + '</h3>' +
      '<div class="fn-grade">' +
      '<label class="campo fn-larga"><span>Empresa *</span><input name="empresa" maxlength="200" required value="' + esc(o.empresa || '') + '" placeholder="Razão social ou nome conhecido"></label>' +
      '<label class="campo"><span>CNPJ</span><input name="cnpj" inputmode="numeric" maxlength="18" value="' + esc(o.cnpj || '') + '" placeholder="00.000.000/0000-00"></label>' +
      '<label class="campo"><span>Município</span><input name="municipio" maxlength="80" value="' + esc(o.municipio || '') + '"></label>' +
      '<label class="campo"><span>Origem *</span><select name="origem">' + opcoes(ORIGENS, o.origem || 'site') + '</select></label>' +
      '<label class="campo"><span>Quem indicou / detalhe</span><input name="origem_detalhe" maxlength="200" value="' + esc(o.origem_detalhe || '') + '" placeholder="Ex.: Escritório X; busca no Google"></label>' +
      '<label class="campo"><span>Serviço</span><input name="servico" maxlength="120" list="fn-servicos" value="' + esc(o.servico || '') + '"></label>' +
      '<label class="campo"><span>Etapa *</span><select name="etapa">' + opcoes(ETAPAS, o.etapa || 'novo') + '</select></label>' +
      '<label class="campo"><span>Contato (nome)</span><input name="contato_nome" maxlength="120" value="' + esc(o.contato_nome || '') + '"></label>' +
      '<label class="campo"><span>Telefone</span><input name="contato_tel" type="tel" inputmode="tel" maxlength="60" value="' + esc(o.contato_tel || '') + '"></label>' +
      '<label class="campo"><span>E-mail</span><input name="contato_email" type="email" maxlength="120" value="' + esc(o.contato_email || '') + '"></label>' +
      '<label class="campo"><span>Valor da proposta (R$)</span><input name="valor_proposta" inputmode="decimal" value="' + esc(o.valor_proposta == null ? '' : String(o.valor_proposta).replace('.', ',')) + '"></label>' +
      '<label class="campo fn-so-fech"><span>Valor fechado (R$) *</span><input name="valor_fechado" inputmode="decimal" value="' + esc(o.valor_fechado == null ? '' : String(o.valor_fechado).replace('.', ',')) + '"></label>' +
      '<label class="campo fn-so-fech"><span>Data do fechamento</span><input name="fechado_em" type="date" value="' + esc(o.fechado_em || '') + '"></label>' +
      '<label class="check fn-larga"><input type="checkbox" name="recorrente"' + (o.recorrente ? ' checked' : '') + '> Tem mensalidade (plano de acompanhamento)</label>' +
      '<label class="campo fn-so-rec"><span>Valor mensal (R$)</span><input name="valor_mensal" inputmode="decimal" value="' + esc(o.valor_mensal == null ? '' : String(o.valor_mensal).replace('.', ',')) + '"></label>' +
      '<label class="campo fn-so-perd"><span>Motivo da perda *</span><select name="motivo_perda">' + opcoes(MOTIVOS, o.motivo_perda || '', 'Escolha') + '</select></label>' +
      '<label class="campo fn-larga"><span>Próximo passo</span><input name="proximo_passo" maxlength="300" value="' + esc(o.proximo_passo || '') + '" placeholder="Ex.: enviar proposta; ligar para confirmar reunião"></label>' +
      '<label class="campo"><span>Data do próximo passo</span><input name="proximo_em" type="date" value="' + esc(o.proximo_em || '') + '"></label>' +
      '<label class="campo fn-larga"><span>Notas</span><textarea name="notas" rows="3" maxlength="4000">' + esc(o.notas || '') + '</textarea></label>' +
      '</div><datalist id="fn-servicos">' + SERVICOS.map(function (s) { return '<option value="' + esc(s) + '">'; }).join('') + '</datalist>' +
      '<div class="fn-form-bts"><button class="btn btn-wa btn-sm" type="submit">' + (novo ? 'Salvar oportunidade' : 'Salvar alteração') + '</button> <button class="btn btn-linha btn-sm" type="button" data-fn-cancela>Cancelar</button>' +
      (novo ? '' : ' <button class="btn btn-linha btn-sm btn-perigo" type="button" data-fn-ex="' + esc(o.id) + '">Excluir</button>') +
      ' <small class="erro" id="fn-erro" hidden></small></div>' +
      '<p class="nota">Não anote CPF. Dados de contato servem só para atender este cliente (LGPD).</p></form>';
  }
  function mostrarCampos(f) {
    var et = f.elements.etapa.value, rec = f.elements.recorrente.checked;
    f.querySelectorAll('.fn-so-fech').forEach(function (e) { e.hidden = et !== 'fechado'; });
    f.querySelectorAll('.fn-so-perd').forEach(function (e) { e.hidden = et !== 'perdido'; });
    f.querySelectorAll('.fn-so-rec').forEach(function (e) { e.hidden = !rec; });
  }
  function abrirForm(o) {
    editando = o && o.id != null ? o.id : 'novo';
    var box = $('fn-form-box'); box.innerHTML = form(o); box.hidden = false;
    var f = $('fn-form'); mostrarCampos(f);
    box.scrollIntoView({ behavior: 'smooth', block: 'start' });
    setTimeout(function () { var i = f.elements.empresa; if (i && !i.value) i.focus(); }, 300);
  }
  function fecharForm() { editando = null; $('fn-form-box').hidden = true; $('fn-form-box').innerHTML = ''; }
  function lerForm(f) {
    var g = function (n) { return String(f.elements[n].value || '').trim(); }, erros = [];
    var o = {
      empresa: masc(g('empresa')), cnpj: g('cnpj') ? fmtCnpj(g('cnpj')) : null, municipio: masc(g('municipio')) || null,
      origem: g('origem'), origem_detalhe: masc(g('origem_detalhe')) || null, servico: masc(g('servico')) || null, etapa: g('etapa'),
      contato_nome: masc(g('contato_nome')) || null, contato_tel: masc(g('contato_tel')) || null, contato_email: g('contato_email') || null,
      valor_proposta: valor(g('valor_proposta')), valor_fechado: null, fechado_em: null, recorrente: f.elements.recorrente.checked,
      valor_mensal: null, motivo_perda: null, proximo_passo: masc(g('proximo_passo')) || null, proximo_em: g('proximo_em') || null, notas: masc(g('notas')) || null
    };
    if (!o.empresa) erros.push('Informe a empresa.');
    if (o.cnpj && !cnpjOk(o.cnpj)) erros.push('CNPJ inválido: confira os dígitos.');
    if (o.contato_email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(o.contato_email)) erros.push('E-mail com formato inválido.');
    if (isNaN(o.valor_proposta)) erros.push('Valor da proposta inválido (use 1.500,00).');
    if (o.recorrente) { o.valor_mensal = valor(g('valor_mensal')); if (isNaN(o.valor_mensal)) erros.push('Valor mensal inválido.'); }
    if (o.etapa === 'fechado') {
      o.valor_fechado = valor(g('valor_fechado'));
      if (o.valor_fechado == null || isNaN(o.valor_fechado)) erros.push('Para marcar como fechado, informe o valor fechado.');
      o.fechado_em = g('fechado_em') || hoje();
    }
    if (o.etapa === 'perdido') { o.motivo_perda = g('motivo_perda') || null; if (!o.motivo_perda) erros.push('Escolha o motivo da perda.'); }
    return { o: o, erros: erros };
  }
  function gravar(id, dados) {
    var q = id == null ? sb.from('oportunidades').insert(dados).select() : dados === null ? sb.from('oportunidades').delete().eq('id', id).select() : sb.from('oportunidades').update(dados).eq('id', id).select();
    return q.then(function (r) {
      if (r.error) return { erro: faltaTabela(r.error) ? 'falta rodar o arquivo supabase/11_funil_e_medicao.sql no Supabase' : r.error.message };
      if (id != null && (!r.data || !r.data.length)) return { erro: 'o banco não deixou alterar (atualize a página).' };
      if (id == null) L.unshift(r.data[0]);
      else if (dados === null) L = L.filter(function (o) { return String(o.id) !== String(id); });
      else L = L.map(function (o) { return String(o.id) === String(id) ? r.data[0] : o; });
      return { ok: true };
    });
  }

  // ---------- Medição do site ----------
  function site() {
    if (okEv === false) return '<p class="nota">A medição do site ainda não está ligada: falta rodar <strong>supabase/11_funil_e_medicao.sql</strong> e publicar o site com o arquivo assets/medicao.js.</p>';
    var lim = Date.now() - 30 * 864e5, l = EV.filter(function (e) { return new Date(e.criado_em).getTime() >= lim; });
    if (!l.length) return '<p class="nota">Nenhuma visita registrada nos últimos 30 dias. A contagem começa quando o site com a medição for publicado. Ela não usa cookie nem identifica o visitante.</p>';
    var c = function (t) { return l.filter(function (e) { return e.tipo === t; }).length; };
    var vis = c('visita'), wa = c('clique_whatsapp'), fo = c('envio_formulario'), em = c('clique_email') + c('clique_telefone');
    var g = {}, pg = {};
    l.forEach(function (e) {
      var k = e.origem || 'direto'; g[k] = g[k] || { v: 0, c: 0 }; if (e.tipo === 'visita') g[k].v++; else g[k].c++;
      if (e.tipo === 'visita') { var p = e.pagina || '/'; pg[p] = (pg[p] || 0) + 1; }
    });
    var ks = Object.keys(g).sort(function (a, b) { return g[b].v - g[a].v; }).slice(0, 10);
    var ps = Object.keys(pg).sort(function (a, b) { return pg[b] - pg[a]; }).slice(0, 8);
    return '<div class="fn-kpis fn-kpis-4">' + [['Visitas (30 dias)', vis], ['Cliques no WhatsApp', wa], ['Formulários enviados', fo], ['Cliques em e-mail ou telefone', em]].map(function (x) { return '<div><span class="fn-kpi">' + x[1] + '</span><span class="fn-kpi-l">' + esc(x[0]) + '</span></div>'; }).join('') + '</div>' +
      '<p class="nota">Taxa de contato: ' + pct(wa + fo + em, vis) + ' das visitas viraram clique de contato.</p>' +
      '<div class="fn-duas"><div><h4>Origem das visitas</h4><table class="tabela p-tabela fn-tab"><thead><tr><th>Origem</th><th>Visitas</th><th>Contatos</th></tr></thead><tbody>' +
      ks.map(function (k) { return '<tr><td data-l="Origem">' + esc(k) + '</td><td data-l="Visitas">' + g[k].v + '</td><td data-l="Contatos">' + g[k].c + '</td></tr>'; }).join('') + '</tbody></table></div>' +
      '<div><h4>Páginas mais vistas</h4><table class="tabela p-tabela fn-tab"><thead><tr><th>Página</th><th>Visitas</th></tr></thead><tbody>' +
      ps.map(function (p) { return '<tr><td data-l="Página">' + esc(p) + '</td><td data-l="Visitas">' + pg[p] + '</td></tr>'; }).join('') + '</tbody></table></div></div>' +
      '<p class="nota">"direto" = endereço digitado, favorito ou aplicativo que não informa a origem. Para medir uma campanha, use links com ?utm_source=... (ex.: ?utm_source=contador&amp;utm_campaign=parceria).</p>';
  }

  // ---------- Tela ----------
  function render() {
    $('fn-radar').innerHTML = radar();
    if (!sb) {
      $('fn-op').innerHTML = '<p class="nota">As oportunidades e a medição do site só funcionam com o login (Supabase), não na prévia local.</p>';
      $('fn-site').innerHTML = ''; return;
    }
    if (okOp === false) {
      $('fn-op').innerHTML = aviso === 'sql'
        ? '<p class="aviso-l amar">Para usar as oportunidades, rode uma vez o arquivo <strong>supabase/11_funil_e_medicao.sql</strong> no Supabase (SQL Editor). Depois, recarregue esta página.</p>'
        : '<p class="aviso-l verm">Erro ao carregar as oportunidades: ' + esc(aviso) + '</p>';
    } else if (okOp) {
      $('fn-op-kpis').innerHTML = kpis();
      $('fn-op-extra').innerHTML = proximos() + porOrigem();
      $('fn-novo').disabled = false;
      lista();
    }
    $('fn-site').innerHTML = site();
  }
  function montarHtml() {
    $('fn-op').innerHTML = '<div id="fn-op-kpis"></div>' +
      '<div class="fn-acoes"><button type="button" class="btn btn-wa btn-sm" id="fn-novo" disabled>+ Nova oportunidade</button></div>' +
      '<div id="fn-form-box" hidden></div>' +
      '<div id="fn-op-extra"></div>' +
      '<h3>Oportunidades</h3><form class="busca fn-filtros" onsubmit="return false">' +
      '<label class="campo"><span>Etapa</span><select id="fn-f-etapa"><option value="abertas">Abertas</option>' + opcoes(ETAPAS, '') + '<option value="">Todas</option></select></label>' +
      '<label class="campo"><span>Origem</span><select id="fn-f-origem">' + opcoes(ORIGENS, '', 'Todas') + '</select></label>' +
      '<label class="campo campo-grande"><span>Buscar</span><input type="search" id="fn-f-q" placeholder="Empresa, CNPJ, contato, município"></label></form>' +
      '<p class="res-info" id="fn-l-info" aria-live="polite"></p><div class="fila" id="fn-cards"></div>';
  }
  function ligar() {
    if (ligado) return; ligado = true;
    montarHtml();
    ['fn-f-etapa', 'fn-f-origem', 'fn-f-q'].forEach(function (id) { $(id).addEventListener('input', lista); });
    $('fn-novo').addEventListener('click', function () { abrirForm(null); });
    var raiz = $('aba-funil');
    raiz.addEventListener('click', function (ev) {
      var b;
      if ((b = ev.target.closest('[data-fn-ed]'))) { var id = b.getAttribute('data-fn-ed'), o = L.filter(function (x) { return String(x.id) === id; })[0]; if (o) abrirForm(o); return; }
      if (ev.target.closest('[data-fn-cancela]')) { fecharForm(); return; }
      if ((b = ev.target.closest('[data-fn-ex]'))) {
        var idx = b.getAttribute('data-fn-ex'), ox = L.filter(function (x) { return String(x.id) === idx; })[0];
        if (!ox || !confirm('Excluir a oportunidade de ' + ox.empresa + '?\n\nNão dá para desfazer. Se o cliente desistiu, prefira marcar a etapa "Perdido" com o motivo.')) return;
        gravar(idx, null).then(function (r) { if (r.erro) { alert('Não foi possível excluir: ' + r.erro); return; } fecharForm(); render(); });
        return;
      }
      if (ev.target.closest('[data-fn-meta]')) {
        var m = prompt('Meta de abordagens (mensagens ou ligações registradas) por semana:', String(META_SEMANA));
        if (m && +m > 0) { META_SEMANA = Math.round(+m); try { localStorage.setItem('fn_meta', String(META_SEMANA)); } catch (e) {} render(); }
      }
    });
    raiz.addEventListener('change', function (ev) { var f = ev.target.closest('#fn-form'); if (f) mostrarCampos(f); });
    raiz.addEventListener('input', function (ev) {
      if (ev.target.name !== 'cnpj' || !ev.target.closest('#fn-form')) return;
      var v = ev.target.value.replace(/\D/g, '').slice(0, 14);
      ev.target.value = v.replace(/^(\d{2})(\d)/, '$1.$2').replace(/^(\d{2})\.(\d{3})(\d)/, '$1.$2.$3').replace(/\.(\d{3})(\d)/, '.$1/$2').replace(/(\d{4})(\d)/, '$1-$2');
    });
    raiz.addEventListener('submit', function (ev) {
      var f = ev.target.closest('#fn-form'); if (!f) return;
      ev.preventDefault();
      var r = lerForm(f), err = $('fn-erro');
      if (r.erros.length) { err.textContent = r.erros.join(' '); err.hidden = false; return; }
      var bt = f.querySelector('[type=submit]'); bt.disabled = true;
      gravar(editando === 'novo' ? null : editando, r.o).then(function (res) {
        if (res.erro) { err.textContent = 'Não foi possível salvar: ' + res.erro; err.hidden = false; bt.disabled = false; return; }
        fecharForm(); render();
      });
    });
  }
  // Abre o formulário já preenchido (ex.: "Criar oportunidade" na ficha da empresa). Se já existe oportunidade aberta do mesmo CNPJ, abre ela.
  function nova(p) {
    if (!okOp) { pre = p; return; }
    var c = p.cnpj && cnpjOk(p.cnpj) ? fmtCnpj(p.cnpj) : null;
    var ja = c ? L.filter(function (o) { return o.cnpj === c && ABERTAS.indexOf(o.etapa) >= 0; })[0] : null;
    abrirForm(ja || { empresa: p.empresa, cnpj: c, municipio: p.municipio, origem: p.origem || 'radar', etapa: 'contato', contato_tel: p.contato_tel, servico: p.servico });
    if (ja) { var e = $('fn-erro'); e.textContent = 'Já existe uma oportunidade aberta para este CNPJ: edite esta.'; e.hidden = false; }
  }

  function abrir(cliente) {
    ligar();
    sb = cliente || null;
    if (sb && okOp === null) carregar(); else render();
  }
  function cliente() { var P = window.PainelDados ? window.PainelDados() : null; return P && P.sb; }

  window.Funil = {
    abrir: abrir,
    // Chamado pela ficha da empresa (botão "Levar ao Funil de vendas").
    nova: function (p) {
      var bt = document.querySelector('.aba[data-aba="funil"]');
      if (bt) bt.click();
      abrir(cliente());
      if (!sb) { alert('As oportunidades só funcionam com o login (Supabase).'); return; }
      if (okOp === null || carregando) { pre = p; return; }
      nova(p);
    }
  };

  // Abre sozinho quando a aba Funil é escolhida (o painel marca a aba atual em <body data-aba>).
  function aoTrocarAba() { if (document.body.getAttribute('data-aba') === 'funil') abrir(cliente()); }
  new MutationObserver(aoTrocarAba).observe(document.body, { attributes: true, attributeFilter: ['data-aba'] });
  aoTrocarAba();
})();
