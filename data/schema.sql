create table if not exists public.item (
    id text primary key,
    name text,
    price int,
    rate numeric(5,2),
    created_at timestamptz default now(),
    updated_at timestamptz default now()
);

grant select, insert, update, delete on public.item to service_role;
