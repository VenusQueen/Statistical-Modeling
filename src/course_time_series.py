"""Portable adaptation of the historical employment time-series notebook."""
import argparse
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from statsmodels.tsa.stattools import adfuller
from statsmodels.tsa.seasonal import STL
from statsmodels.graphics.tsaplots import plot_acf,plot_pacf

def run(path,out,date_col="DATE",value_col="SMU36935616562440001"):
    df=pd.read_csv(path)
    dates=pd.to_datetime(df[date_col],errors="raise")
    y=pd.Series(pd.to_numeric(df[value_col],errors="raise").to_numpy(),index=dates).sort_index()
    if len(y)<40 or not np.isfinite(y).all() or y.index.to_period("M").duplicated().any():
        raise ValueError("Expected at least 40 finite observations, one per month")
    months=y.index.to_period("M")
    if not months.equals(pd.period_range(months[0],months[-1],freq="M")):
        raise ValueError("Monthly series must be contiguous")
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    series={"original":y,"seasonal_diff_12":y.diff(12).dropna(),"first_diff_1":y.diff().dropna()}
    rows=[]
    for name,s in series.items():
        stat,p,lag,nobs,*_=adfuller(s)
        rows.append(dict(series=name,adf_statistic=stat,p_value=p,lags=lag,nobs=nobs))
    pd.DataFrame(rows).to_csv(out/"adf.csv",index=False)
    fig,ax=plt.subplots(figsize=(10,4))
    ax.plot(y);ax.axvspan(pd.Timestamp("2020-03-01"),pd.Timestamp("2021-12-31"),alpha=.15)
    fig.tight_layout();fig.savefig(out/"series.png");plt.close(fig)
    result=STL(y,period=12).fit()
    fig=result.plot();fig.tight_layout();fig.savefig(out/"stl.png");plt.close(fig)
    d=series["seasonal_diff_12"]
    lags=min(36,len(d)//2-1)
    fig,axes=plt.subplots(1,2,figsize=(12,4))
    plot_acf(d,lags=lags,ax=axes[0]);plot_pacf(d,lags=lags,ax=axes[1])
    fig.tight_layout();fig.savefig(out/"acf_pacf.png");plt.close(fig)
    print(pd.DataFrame(rows).to_string(index=False))

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input");p.add_argument("--out",default="results/time_series")
    p.add_argument("--date-column",default="DATE");p.add_argument("--value-column",default="SMU36935616562440001")
    a=p.parse_args();run(a.input,a.out,a.date_column,a.value_column)
