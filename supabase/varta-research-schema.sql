-- VARTA Forgotten Shareholders research backend.
-- Applied to the existing VARTA Supabase project on 2026-12-10.
-- Private schema: no anon/authenticated access. Server-side service_role only.
create schema if not exists varta_research;
revoke all on schema varta_research from public, anon, authenticated;
grant usage on schema varta_research to service_role;

create table if not exists varta_research.issuer_master (
  cin text primary key,
  legal_name text not null,
  company_status text,
  listing_status text,
  registration_date date,
  registered_state text,
  source_dataset text not null,
  source_url text not null,
  source_published_at timestamptz,
  retrieved_at timestamptz not null default now(),
  evidence_status text not null default 'pending_review'
    check (evidence_status in ('pending_review','verified','conflicting','stale')),
  review_notes text
);

create table if not exists varta_research.company_history_events (
  id uuid primary key default gen_random_uuid(),
  cin_before text,
  cin_after text,
  old_legal_name text,
  new_legal_name text,
  event_type text not null,
  isin_before text,
  isin_after text,
  announcement_date date,
  effective_date date,
  source_authority text not null,
  source_title text not null,
  source_url text not null,
  source_page_or_clause text,
  evidence_class text not null default 'unclassified',
  verification_status text not null default 'pending'
    check (verification_status in ('verified','secondary_lead','pending','conflicting','not_found','not_applicable')),
  review_notes text,
  created_at timestamptz not null default now()
);

create table if not exists varta_research.market_quotes (
  id uuid primary key default gen_random_uuid(),
  isin text,
  symbol text,
  exchange text not null,
  price numeric(20,6) not null check (price > 0),
  currency text not null default 'INR',
  quote_timestamp timestamptz not null,
  retrieved_at timestamptz not null default now(),
  provider text not null,
  licence_reference text,
  source_url text,
  display_permitted boolean not null default false
);

create table if not exists varta_research.integration_registry (
  connector_code text primary key,
  authority text not null,
  integration_mode text not null,
  status text not null check (status in ('planned','awaiting_credentials','awaiting_contract','restricted_access','configured','tested','active','paused')),
  documentation_url text,
  required_permissions text[] not null default '{}',
  secret_name_reference text,
  last_tested_at timestamptz,
  notes text,
  updated_at timestamptz not null default now()
);

alter table varta_research.issuer_master enable row level security;
alter table varta_research.company_history_events enable row level security;
alter table varta_research.market_quotes enable row level security;
alter table varta_research.integration_registry enable row level security;

revoke all on all tables in schema varta_research from public, anon, authenticated;
grant all on all tables in schema varta_research to service_role;
