from statsmodels.tsa.api import VAR
model = VAR(df[["m2_growth","credit_growth","cpi_yoy","policy_rate"]].dropna())
res = model.fit(maxlags=6, ic="aic")
irf = res.irf(12); irf.plot(orth=True)