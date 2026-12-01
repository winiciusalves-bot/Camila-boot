// Contagem de visitas do site (30/11/2026): conta visitas e cliques de contato, para saber o que traz clientes.
// Uma visita = a entrada no site numa aba do navegador (as páginas seguintes, na mesma aba, não contam de novo),
// ou uma nova entrada vinda de outra origem. A página gravada na visita é a página de entrada.
// Sem cookie, sem identificador do visitante e sem IP na tabela. Grava só: tipo do evento, página,
// origem (utm_source ou o domínio que trouxe a visita), campanha (utm_campaign), se é celular ou computador e o dia (o banco guarda só a data).
// Não conta quem ativou "Não rastrear" (Do Not Track / Global Privacy Control) nem quem pediu na página de privacidade.
// Desliga em config.js (medicao: false). Grava pela função registrar_evento (supabase/11_funil_e_medicao.sql).
(function () {
  'use strict';
  var C = window.SITE_CONFIG || {};
  // Botões "não contar minhas visitas" / "voltar a contar" (página de privacidade)
  window.OrigemMedicao = {
    desligar: function () { try { localStorage.setItem('origem_sem_medicao', '1'); return true; } catch (e) { return false; } },
    ligar: function () { try { localStorage.removeItem('origem_sem_medicao'); return true; } catch (e) { return false; } },
    desligada: function () { try { return localStorage.getItem('origem_sem_medicao') === '1'; } catch (e) { return false; } }
  };
  if (!C.medicao || !C.supabaseUrl || !C.supabaseAnonKey || !window.fetch || !window.URLSearchParams) return;
  var nav = window.navigator || {};
  if (nav.doNotTrack === '1' || window.doNotTrack === '1' || nav.globalPrivacyControl === true) return;
  try { if (localStorage.getItem('origem_sem_medicao') === '1') return; } catch (e) {}
  if (location.protocol === 'file:' || /^(localhost|127\.|10\.|192\.168\.)/.test(location.hostname)) return;   // prévias locais não contam
  if (/--.+\.netlify\.app$/.test(location.hostname)) return;   // prévias do Netlify (ex.: deploy-preview-26--site.netlify.app) não contam

  var url = C.supabaseUrl.replace(/\/$/, '') + '/rest/v1/rpc/registrar_evento';
  var cab = { apikey: C.supabaseAnonKey, 'Content-Type': 'application/json' };
  if (/^eyJ/.test(C.supabaseAnonKey)) cab.Authorization = 'Bearer ' + C.supabaseAnonKey;

  function limpa(s, n) { return String(s || '').toLowerCase().replace(/[^a-z0-9._-]/g, '').slice(0, n); }
  var q = new URLSearchParams(location.search);
  var origem = limpa(q.get('utm_source'), 40), campanha = limpa(q.get('utm_campaign'), 40);
  if (!origem && document.referrer) {
    try { var h = new URL(document.referrer).hostname.replace(/^www\./, ''); if (h && h !== location.hostname.replace(/^www\./, '')) origem = limpa(h, 40); } catch (e) {}
  }
  // Guarda a origem da entrada e a marca de "visita já contada" só durante a visita (somem ao fechar a aba)
  var nova = true;
  try {
    var antes = sessionStorage.getItem('origem_ent') || '';
    if (sessionStorage.getItem('origem_contada') === '1' && (!origem || origem === antes)) nova = false;
    if (origem) sessionStorage.setItem('origem_ent', origem); else origem = antes;
    if (campanha) sessionStorage.setItem('origem_camp', campanha); else campanha = sessionStorage.getItem('origem_camp') || '';
    sessionStorage.setItem('origem_contada', '1');
  } catch (e) {}
  var pagina = ((location.pathname || '/').replace(/\.html$/, '').replace(/\/index$/, '/').replace(/[^a-zA-Z0-9/_.-]/g, '') || '/').slice(0, 60);
  var disp = window.matchMedia && window.matchMedia('(max-width: 760px)').matches ? 'celular' : 'computador';

  function enviar(tipo, onde) {
    if (window.OrigemMedicao.desligada()) return;   // o botão "não contar" vale na hora, inclusive nesta página
    try {
      fetch(url, {
        method: 'POST', headers: cab, credentials: 'omit',
        body: JSON.stringify({ p_tipo: tipo, p_pagina: onde || pagina, p_origem: origem || null, p_campanha: campanha || null, p_dispositivo: disp })
      }).catch(function () {});
    } catch (e) {}
  }
  if (nova) enviar('visita');

  // Cliques de contato. O formulário abre o WhatsApp sozinho: conta como "envio_formulario".
  document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('a[href]') : null;
    if (!a) return;
    var h = a.getAttribute('href') || '', sec = a.parentElement ? a.parentElement.closest('section[id]') : null;
    var onde = pagina + (a.classList.contains('wa-flutua') ? '#flutuante' : sec ? '#' + sec.id : a.closest('footer') ? '#rodape' : '');
    if (/wa\.me|api\.whatsapp\.com/i.test(a.href || '')) enviar('clique_whatsapp', onde);
    else if (/^mailto:/i.test(h)) enviar('clique_email', onde);
    else if (/^tel:/i.test(h)) enviar('clique_telefone', onde);
  }, true);
  var f = document.getElementById('form-wa');
  if (f) f.addEventListener('submit', function () {
    var e = document.getElementById('e-form');   // o app.js valida antes; só conta se não deu erro
    if (!e || e.hidden) enviar('envio_formulario', pagina + '#contato');
  });

})();
