SELECT bs_month_name, category,
       100.0*(cpi/LAG(cpi,12) OVER (PARTITION BY category ORDER BY date_key)-1) AS yoy,
       weight*(cpi/LAG(cpi,12) OVER (PARTITION BY category ORDER BY date_key)-1)*100 AS contribution_pp
FROM gold.fact_cpi JOIN dim_date USING(date_key);