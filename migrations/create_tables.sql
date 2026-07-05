-- SQL migration (simple, non-audit production-ready version requires improvements)

CREATE TABLE IF NOT EXISTS trials (
  nct_id TEXT PRIMARY KEY,
  title TEXT,
  status TEXT,
  phase TEXT,
  conditions JSONB,
  summary TEXT,
  inclusion_text TEXT,
  exclusion_text TEXT,
  enrollment INTEGER,
  sponsor TEXT,
  last_updated TIMESTAMP
);

CREATE TABLE IF NOT EXISTS sites (
  id SERIAL PRIMARY KEY,
  trial_nct_id TEXT REFERENCES trials(nct_id) ON DELETE CASCADE,
  name TEXT,
  address TEXT,
  city TEXT,
  state TEXT,
  country TEXT,
  zip TEXT,
  lat DOUBLE PRECISION,
  lon DOUBLE PRECISION,
  contact_name TEXT,
  contact_email TEXT
);

CREATE TABLE IF NOT EXISTS users (
  id SERIAL PRIMARY KEY,
  email TEXT UNIQUE,
  profile JSONB
);

CREATE TABLE IF NOT EXISTS matches (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
  trial_nct_id TEXT,
  score INTEGER,
  matched_on JSONB,
  created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS contacts (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
  trial_nct_id TEXT,
  site_id INTEGER,
  message TEXT,
  status TEXT,
  created_at TIMESTAMP DEFAULT now()
);
