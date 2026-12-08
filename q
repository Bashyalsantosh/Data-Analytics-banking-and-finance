CREATE SCHEMA IF NOT EXISTS bronze;
CREATE SCHEMA IF NOT EXISTS silver;
CREATE SCHEMA IF NOT EXISTS gold;
CREATE SCHEMA IF NOT EXISTS config;

CREATE TABLE IF NOT EXISTS bronze.loans (
  loan_id             BIGINT,
  year                INT,
  sector              TEXT,
  loan_amount_npr     NUMERIC(18,2),
  ltv                 NUMERIC(6,4),
  interest_rate       NUMERIC(6,3),
  tenor_months        INT,
  prior_delinquencies INT,
  dpd                 INT,
  gdp_growth          NUMERIC(6,2),
  cpi_yoy             NUMERIC(6,2),
  default_12m         SMALLINT,
  _src_file           TEXT,
  _loaded_at          TIMESTAMPTZ DEFAULT now()
);
CREATE INDEX IF NOT EXISTS ix_bronze_loans_year ON bronze.loans(year);

-- नियामकीय सीमा: कोडमा hard-code नगर्ने
CREATE TABLE IF NOT EXISTS config.reg_parameters (
  metric         TEXT NOT NULL,
  bank_class     TEXT NOT NULL,
  min_value      NUMERIC,
  max_value      NUMERIC,
  effective_from DATE NOT NULL,
  source_ref     TEXT,                 -- निर्देशन नम्बर / मिति
  PRIMARY KEY (metric, bank_class, effective_from)
);
-- मानहरू हालको NRB निर्देशनबाट प्रमाणित गरेर मात्र भर्नुहोस् (यहाँ जानाजान खाली राखिएको छ)