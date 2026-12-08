CREATE OR REPLACE FUNCTION gold.check_compliance(p_date DATE)
RETURNS TABLE(bank_id INT, metric TEXT, actual NUMERIC, minimum NUMERIC, breached BOOLEAN) AS $$
  SELECT f.bank_id, p.metric, f.value, p.min_value, f.value < p.min_value
  FROM gold.fact_bank_metrics f
  JOIN config.reg_parameters p ON p.metric = f.metric
   AND p.bank_class = f.bank_class AND p.effective_from <= p_date
  WHERE f.report_date = p_date;
$$ LANGUAGE sql;