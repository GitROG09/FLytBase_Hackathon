CREATE TABLE IF NOT EXISTS accounts (
    id TEXT PRIMARY KEY,
    account_id TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,

    category TEXT NOT NULL,
    category_folder TEXT,

    vertical TEXT NOT NULL,
    region TEXT,

    arr NUMERIC(14, 2) NOT NULL DEFAULT 0,

    docks TEXT,

    crm_health TEXT,
    crm_sentiment TEXT,
    tier TEXT,

    cs_owner TEXT,
    se_owner TEXT,
    champion_tagged TEXT,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);


CREATE TABLE IF NOT EXISTS documents (
    id BIGSERIAL PRIMARY KEY,

    account_id TEXT NOT NULL
        REFERENCES accounts(id)
        ON DELETE CASCADE,

    file TEXT NOT NULL,
    title TEXT NOT NULL,
    type TEXT NOT NULL,
    document_date DATE,

    content TEXT,

    content_hash TEXT,

    is_available BOOLEAN NOT NULL DEFAULT TRUE,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    UNIQUE(account_id, file)
);


CREATE TABLE IF NOT EXISTS usage (
    id BIGSERIAL PRIMARY KEY,

    account_id TEXT NOT NULL
        REFERENCES accounts(id)
        ON DELETE CASCADE,

    month DATE NOT NULL,

    flight_hours NUMERIC(12, 2) NOT NULL DEFAULT 0,
    missions INTEGER NOT NULL DEFAULT 0,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    UNIQUE(account_id, month)
);


CREATE INDEX IF NOT EXISTS idx_documents_account
    ON documents(account_id);


CREATE INDEX IF NOT EXISTS idx_documents_type
    ON documents(type);


CREATE INDEX IF NOT EXISTS idx_usage_account
    ON usage(account_id);


CREATE INDEX IF NOT EXISTS idx_usage_month
    ON usage(month);