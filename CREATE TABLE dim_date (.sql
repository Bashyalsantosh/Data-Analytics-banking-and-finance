CREATE TABLE dim_date (
  date_key      INT PRIMARY KEY,         -- 20260315
  ad_date       DATE NOT NULL,
  bs_year       INT, bs_month INT, bs_day INT,
  bs_month_name TEXT,                    -- बैशाख, जेठ ...
  fiscal_year   TEXT,                    -- 2082/83 (श्रावण–आषाढ)
  fiscal_quarter INT,
  is_holiday    BOOLEAN
);