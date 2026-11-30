-- Funil de vendas e medição do site (30/11/2026, revisão estratégica).
--  1) oportunidades: funil de TODOS os canais (Radar, site, indicação de contador, Google, Sebrae...),
--     com etapa, valor da proposta, valor fechado, contrato mensal e motivo da perda.
--  2) site_eventos + registrar_evento(): contagem anônima de visitas e cliques do site.
--     Sem cookie, sem IP, sem nome, sem telefone: só tipo do evento, página, origem (utm ou domínio que indicou),
--     campanha e se é celular ou computador. O visitante não é identificado.
-- Pode rodar mais de uma vez (idempotente). Não mexe em nenhuma tabela existente.

-- ---------- 1) Oportunidades ----------
create table if not exists public.oportunidades (
  id bigint generated always as identity primary key,
  criado_em timestamptz not null default now(),
  autor_email text not null default (auth.jwt() ->> 'email'),
  editado_em timestamptz,
  editado_por text,
  empresa text not null check (length(trim(empresa)) between 1 and 200),
  cnpj text check (cnpj is null or cnpj ~ '^\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}$'),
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
  motivo_perda text check (motivo_perda is null or motivo_perda in ('preco','sem_urgencia','ja_tem_consultoria','nao_precisa','sem_resposta','fora_do_escopo','outro')),
  proximo_passo text check (proximo_passo is null or length(proximo_passo) <= 300),
  proximo_em date,
  fechado_em date,
  notas text check (notas is null or length(notas) <= 4000)
);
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

-- ---------- 2) Medição anônima do site ----------
create table if not exists public.site_eventos (
  id bigint generated always as identity primary key,
  criado_em timestamptz not null default now(),
  tipo text not null check (tipo in ('visita','clique_whatsapp','clique_email','clique_telefone','envio_formulario')),
  pagina text check (pagina is null or length(pagina) <= 120),
  origem text check (origem is null or length(origem) <= 80),
  campanha text check (campanha is null or length(campanha) <= 80),
  dispositivo text check (dispositivo is null or dispositivo in ('celular','computador'))
);
create index if not exists site_eventos_criado_idx on public.site_eventos (criado_em desc);

alter table public.site_eventos enable row level security;
revoke all on public.site_eventos from anon, authenticated;
drop policy if exists ler on public.site_eventos;
create policy ler on public.site_eventos for select to authenticated using (public.eh_autorizado());
grant select on public.site_eventos to authenticated;
grant all on public.site_eventos to service_role;

-- O site grava só por esta função (o visitante não escreve direto na tabela e não lê nada).
-- Travas contra enxurrada: no máximo 120 eventos por minuto e 5.000 por dia no site inteiro
-- (o tráfego real é bem menor; a trava protege o espaço do plano grátis do Supabase).
-- Limpeza: eventos com mais de 400 dias são apagados aos poucos pela própria função.
create or replace function public.registrar_evento(p_tipo text, p_pagina text default null, p_origem text default null, p_campanha text default null, p_dispositivo text default null)
returns void language plpgsql security definer set search_path = public as $$
begin
  if p_tipo is null or p_tipo not in ('visita','clique_whatsapp','clique_email','clique_telefone','envio_formulario') then return; end if;
  if (select count(*) from site_eventos where criado_em > now() - interval '1 minute') >= 120 then return; end if;
  if (select count(*) from site_eventos where criado_em > now() - interval '1 day') >= 5000 then return; end if;
  if random() < 0.02 then delete from site_eventos where criado_em < now() - interval '400 days'; end if;
  insert into site_eventos (tipo, pagina, origem, campanha, dispositivo)
  values (p_tipo,
          left(nullif(regexp_replace(coalesce(p_pagina, ''), '[^a-zA-Z0-9/_.#-]', '', 'g'), ''), 120),
          left(nullif(lower(regexp_replace(coalesce(p_origem, ''), '[^a-zA-Z0-9._-]', '', 'g')), ''), 80),
          left(nullif(lower(regexp_replace(coalesce(p_campanha, ''), '[^a-zA-Z0-9._-]', '', 'g')), ''), 80),
          case when p_dispositivo in ('celular','computador') then p_dispositivo end);
end $$;
revoke all on function public.registrar_evento(text, text, text, text, text) from public;
grant execute on function public.registrar_evento(text, text, text, text, text) to anon, authenticated;

-- Conferência rápida depois de rodar:
--   select count(*) from public.oportunidades;   -- 0 no começo
--   select public.registrar_evento('visita', '/teste', 'teste', null, 'computador');
--   select * from public.site_eventos order by id desc limit 1;   -- deve mostrar a linha de teste
--   delete from public.site_eventos where origem = 'teste';
