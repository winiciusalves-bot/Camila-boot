// ===== CONFIGURAÇÃO DO SITE (edite só este arquivo) =====
window.SITE_CONFIG = {
  // WhatsApp com DDI 55 + DDD + número, só dígitos. PROVISÓRIO: troque pelo número real.
  whatsapp: '5521999972926',
  whatsappProvisorio: false,
  nomeEmpresa: 'Origem Consultoria Ambiental',
  email: 'origemconsultoriaambiental@gmail.com',

  // Dados que aparecem no rodapé de todas as páginas. Campo vazio não aparece (nada de "a informar").
  // PREENCHER assim que tiver: dão credibilidade ao site e ao perfil no Google.
  cnpj: '',              // CNPJ da Origem, ex.: '00.000.000/0001-00'
  creaEmpresa: '',       // registro da EMPRESA no CREA-RJ
  creaResponsavel: '',   // registro PROFISSIONAL da responsável técnica no CREA-RJ
  creaRegistro: '',      // (nome antigo de creaEmpresa; continua valendo)
  responsavelTecnico: 'Camila Costa da Silva, Engenheira Ambiental e Sanitarista',

  // Contagem de visitas e cliques sem identificar o visitante (sem cookie, sem IP, sem nome, só o dia). false desliga.
  // Só passa a contar depois de rodar supabase/11_funil_e_medicao.sql.
  medicao: true,

  // Área restrita (Supabase). Preencha com os dados do SEU projeto Supabase:
  // Project Settings > API > Project URL e "anon public key".
  // A chave "anon" é pública por natureza; a proteção vem das regras RLS do banco.
  // NUNCA coloque aqui a chave "service_role".
  supabaseUrl: 'https://mxfgezgmyowqjmaibdkl.supabase.co',
  supabaseAnonKey: 'sb_publishable_yhfI7P_ta7mEb21czhdhRA_Fd1zuJNC'
};
