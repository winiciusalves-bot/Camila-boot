-- Funil de vendas e medição do site (30/11/2026, revisão estratégica).
--  1) oportunidades: funil de TODOS os canais (Radar, site, indicação de contador, Google, Sebrae...),
--     com etapa, valor da proposta, valor fechado, contrato mensal e motivo da perda.
--  2) site_eventos + registrar_evento(): contagem de visitas e cliques do site, sem identificar o visitante.
--     Sem cookie, sem IP, sem nome, sem telefone: só tipo do evento, página, origem (utm ou domínio que indicou),
--     campanha, se é celular ou computador e o DIA (sem a hora, para não dar para ligar uma visita a uma mensagem enviada).
--     Revisado em 30/11/2026 depois da revisão independente: só o dia, trava de 1.000 eventos por dia, campos mais curtos
--     e limpeza dos eventos com mais de 400 dias feita pela coleta diária (coletor/coletar.py), fora da função pública.
--     Terceira frente da revisão (30/11/2026): CNPJ alfanumérico (Receita, a partir de julho de 2026), campo "mensalidade até"
--     (plano encerrado deixa de somar na receita mensal) e resumo_site(), que soma a contagem no banco
--     (o painel lia os eventos um a um e parava em 1.000 linhas).
--  3) Limpeza (01/12/2026): apaga das empresas os endereços de perfil pessoal do LinkedIn (linkedin.com/in/...) já gravados.
-- Pode rodar mais de uma vez (idempotente). Das tabelas que já existiam, só mexe na lista "redes" de empresas.site_contatos (item 3).

-- ---------- 1) Oportunidades ----------
create table if not exists public.oportunidades (
  id bigint generated always as identity primary key,
  criado_em timestamptz not null default now(),
  autor_email text not null default (auth.jwt() ->> 'email'),
  editado_em timestamptz,
  editado_por text,
  empresa text not null check (length(trim(empresa)) between 1 and 200),
  cnpj text,   -- formato e regra no fim desta seção (aceita o CNPJ alfanumérico)
  contato_nome text check (contato_nome is null or length(contato_nome) <= 120),
  contato_tel text check (contato_tel is null or length(contato_tel) <= 60),
  contato_email text check (contato_email is null or length(contato_email) <= 120),
  municipio text check (municipio is null or length(municipio) <= 80),
  origem text not null check (origem in ('radar','site','whatsapp_direto','indicacao_contador','indicacao_advogado','indicacao_cliente','sebrae','associacao','google','evento','outro')),
  origem_detalhe text check (origem_detalhe is null or length(origem_detalhe) <= 200),
  servico text check (servico is null or length(servico) <= 120),
  etapa text not null default 'novo' check (etapa in ('novo','contato','diagnostico','proposta','negociacao','fechado','perdido')),
  valor_proposta numeric(12,2) check (valor_proposta is null or valor_proposta >= 0),
  valor_fechado numeric(12,2) check (valor_fechado is null or valor_fechado >= 0),
  recorrente boolean not null default false,
  valor_mensal numeric(12,2) check (valor_mensal is null or valor_mensal >= 0),
  mensal_ate date,   -- fim do plano mensal; vazio = plano ativo
  motivo_perda text check (motivo_perda is null or motivo_perda in ('preco','sem_urgencia','ja_tem_consultoria','nao_precisa','sem_resposta','fora_do_escopo','outro')),
  proximo_passo text check (proximo_passo is null or length(proximo_passo) <= 300),
  proximo_em date,
  fechado_em date,
  notas text check (notas is null or length(notas) <= 4000)
);
-- Para quem rodou uma versão anterior deste arquivo: coluna nova e regra do CNPJ refeitas (idempotente).
alter table public.oportunidades add column if not exists mensal_ate date;
-- CNPJ: 12 posições com letra maiúscula ou número e 2 dígitos verificadores numéricos (Receita Federal, CNPJ alfanumérico,
-- a partir de julho de 2026). O formato antigo, só com números, continua valendo. O dígito é conferido na tela.
alter table public.oportunidades drop constraint if exists oportunidades_cnpj_check;
alter table public.oportunidades add constraint oportunidades_cnpj_check
  check (cnpj is null or cnpj ~ '^[0-9A-Z]{2}\.[0-9A-Z]{3}\.[0-9A-Z]{3}/[0-9A-Z]{4}-[0-9]{2}$');
create index if not exists oportunidades_etapa_idx on public.oportunidades (etapa, proximo_em);
create index if not exists oportunidades_cnpj_idx on public.oportunidades (cnpj);
drop trigger if exists oportunidades_editado on public.oportunidades;
create trigger oportunidades_editado before update on public.oportunidades for each row execute function public.carimbar_edicao();

alter table public.oportunidades enable row level security;
revoke all on public.oportunidades from anon;
drop policy if exists ler on public.oportunidades;
create policy ler on public.oportunidades for select to authenticated using (public.eh_autorizado());
drop policy if exists incluir on public.oportunidades;
create policy incluir on public.oportunidades for insert to authenticated with check (public.eh_autorizado());
drop policy if exists editar on public.oportunidades;
create policy editar on public.oportunidades for update to authenticated using (public.eh_autorizado()) with check (public.eh_autorizado());
drop policy if exists excluir on public.oportunidades;
create policy excluir on public.oportunidades for delete to authenticated using (public.eh_autorizado());
grant select, insert, update, delete on public.oportunidades to authenticated;
grant all on public.oportunidades to service_role;

-- ---------- 2) Contagem de visitas do site (sem identificar o visitante) ----------
create table if not exists public.site_eventos (
  id bigint generated always as identity primary key,
  criado_em timestamptz not null default (date_trunc('day', now() at time zone 'America/Sao_Paulo') at time zone 'America/Sao_Paulo'),   -- só o dia (meia-noite de Brasília)
  tipo text not null check (tipo in ('visita','clique_whatsapp','clique_email','clique_telefone','envio_formulario')),
  pagina text check (pagina is null or length(pagina) <= 80),
  origem text check (origem is null or length(origem) <= 40),
  campanha text check (campanha is null or length(campanha) <= 40),
  dispositivo text check (dispositivo is null or dispositivo in ('celular','computador'))
);
create index if not exists site_eventos_criado_idx on public.site_eventos (criado_em desc);
-- Se a tabela já existia (versão anterior deste arquivo), passa a gravar só o dia e corta a hora do que já foi gravado.
alter table public.site_eventos alter column criado_em set default (date_trunc('day', now() at time zone 'America/Sao_Paulo') at time zone 'America/Sao_Paulo');
update public.site_eventos set criado_em = date_trunc('day', criado_em at time zone 'America/Sao_Paulo') at time zone 'America/Sao_Paulo'
 where criado_em <> date_trunc('day', criado_em at time zone 'America/Sao_Paulo') at time zone 'America/Sao_Paulo';

alter table public.site_eventos enable row level security;
revoke all on public.site_eventos from anon, authenticated;
drop policy if exists ler on public.site_eventos;
create policy ler on public.site_eventos for select to authenticated using (public.eh_autorizado());
grant select on public.site_eventos to authenticated;
grant all on public.site_eventos to service_role;

-- O site grava só por esta função (o visitante não escreve direto na tabela e não lê nada).
-- Trava contra enxurrada: no máximo 1.000 eventos por dia no site inteiro (o tráfego real é bem menor).
-- Com 1.000 por dia e 400 dias de guarda, a tabela fica abaixo de 400 mil linhas curtas, longe do limite de 500 MB do plano grátis.
-- A trava vale para o site todo: quem tiver a chave pública pode gastar a cota do dia ou inflar a contagem.
-- Por isso o painel mostra a contagem como indicativa. A limpeza (mais de 400 dias) é feita pela coleta diária.
create or replace function public.registrar_evento(p_tipo text, p_pagina text default null, p_origem text default null, p_campanha text default null, p_dispositivo text default null)
returns void language plpgsql security definer set search_path = public as $$
begin
  if p_tipo is null or p_tipo not in ('visita','clique_whatsapp','clique_email','clique_telefone','envio_formulario') then return; end if;
  if (select count(*) from site_eventos
       where criado_em >= date_trunc('day', now() at time zone 'America/Sao_Paulo') at time zone 'America/Sao_Paulo') >= 1000 then return; end if;
  insert into site_eventos (tipo, pagina, origem, campanha, dispositivo)
  values (p_tipo,
          left(nullif(regexp_replace(coalesce(p_pagina, ''), '[^a-zA-Z0-9/_.#-]', '', 'g'), ''), 80),
          left(nullif(lower(regexp_replace(coalesce(p_origem, ''), '[^a-zA-Z0-9._-]', '', 'g')), ''), 40),
          left(nullif(lower(regexp_replace(coalesce(p_campanha, ''), '[^a-zA-Z0-9._-]', '', 'g')), ''), 40),
          case when p_dispositivo in ('celular','computador') then p_dispositivo end);
end $$;
revoke all on function public.registrar_evento(text, text, text, text, text) from public;
grant execute on function public.registrar_evento(text, text, text, text, text) to anon, authenticated;

-- Resumo da contagem para o painel (aba Funil): soma no banco os últimos p_dias dias (1 a 400).
-- Devolve uma linha só, em JSON: totais por tipo, visitas e contatos por origem, visitas por página de entrada.
-- Roda com a permissão de quem chama (security invoker): só usuário autorizado enxerga site_eventos.
create or replace function public.resumo_site(p_dias integer default 30)
returns jsonb language sql stable security invoker set search_path = public as $$
  with ev as (
    select tipo, coalesce(pagina, '/') as pagina, coalesce(origem, 'direto') as origem
      from site_eventos
     where criado_em >= (date_trunc('day', now() at time zone 'America/Sao_Paulo')
                         - make_interval(days => greatest(1, least(coalesce(p_dias, 30), 400)) - 1)) at time zone 'America/Sao_Paulo'
  )
  select jsonb_build_object(
    'dias', greatest(1, least(coalesce(p_dias, 30), 400)),
    'tipos', coalesce((select jsonb_object_agg(tipo, n) from (select tipo, count(*) as n from ev group by tipo) t), '{}'::jsonb),
    'origens', coalesce((select jsonb_agg(jsonb_build_object('origem', origem, 'visitas', v, 'contatos', c) order by v desc, c desc)
                           from (select origem, count(*) filter (where tipo = 'visita') as v, count(*) filter (where tipo <> 'visita') as c
                                   from ev group by origem order by 2 desc, 3 desc limit 30) o), '[]'::jsonb),
    'paginas', coalesce((select jsonb_agg(jsonb_build_object('pagina', pagina, 'visitas', n) order by n desc)
                           from (select pagina, count(*) as n from ev where tipo = 'visita' group by pagina order by 2 desc limit 30) p), '[]'::jsonb)
  );
$$;
revoke all on function public.resumo_site(integer) from public, anon;
grant execute on function public.resumo_site(integer) to authenticated;

-- ---------- 3) Limpeza: perfil pessoal do LinkedIn ----------
-- Revisão de 30/11/2026 (LGPD, art. 6º, III): perfil pessoal do LinkedIn é dado pessoal e não fica guardado.
-- A coleta deixa de buscar esses endereços (coletor/coletar.py, mesmo PR); aqui saem os que já estavam no banco
-- (consulta de 01/12/2026: 4 endereços em 3 empresas, todos em empresas.site_contatos -> 'redes').
-- Só a lista "redes" muda; páginas de empresa (linkedin.com/company), e-mails e telefones ficam.
-- Não é dado-fonte: o endereço continua público no site de cada empresa. Rodar de novo não muda nada.
do $$
begin
  if exists (select 1 from information_schema.columns
              where table_schema = 'public' and table_name = 'empresas'
                and column_name = 'site_contatos' and data_type = 'jsonb') then
    execute $q$
      update public.empresas e
         set site_contatos = jsonb_set(e.site_contatos, '{redes}',
               coalesce((select jsonb_agg(r.v order by r.i)
                           from jsonb_array_elements(e.site_contatos -> 'redes') with ordinality as r(v, i)
                          where r.v::text not ilike '%linkedin.com/in/%'), '[]'::jsonb))
       where jsonb_typeof(e.site_contatos -> 'redes') = 'array'
         and (e.site_contatos -> 'redes')::text ilike '%linkedin.com/in/%'
    $q$;
  end if;
end $$;

-- Conferência rápida depois de rodar:
--   select count(*) from public.empresas where site_contatos::text ilike '%linkedin.com/in/%';   -- deve dar 0
--   select count(*) from public.oportunidades;   -- 0 no começo
--   select public.registrar_evento('visita', '/teste', 'teste', null, 'computador');
--   select * from public.site_eventos order by id desc limit 1;   -- deve mostrar a linha de teste
--   delete from public.site_eventos where origem = 'teste';
--   (logado no painel) a aba Funil mostra a contagem pelo resumo_site(30).
