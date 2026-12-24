import numpy as np
import pandas as pd

years = np.array([2001, 2011, 2021])
hdi_cols = ["2001 HDI", "HDI 2011", "HDI 2021"]

# load data directly from your CSV
df = pd.read_csv("India Data - Total Data Sheet Final (1).csv")


def predict_hdi_2031(row):
    vals = row[hdi_cols].values.astype(float)
    m, b = np.polyfit(years, vals, 1)
    return round(m * 2031 + b, 3)


def predict_daly_exp(row, cols):
    hdi = row[hdi_cols].values.astype(float)
    daly = row[cols].values.astype(float)
    m, b = np.polyfit(hdi, np.log(daly), 1)
    pred = np.exp(m * row["HDI 2031"] + b)

    # don't let communicable DALYs jump up if HDI is improving
    if row["HDI 2031"] > hdi[-1]:
        return min(pred, daly[-1])
    return pred


def predict_daly_linear(row, cols):
    hdi = row[hdi_cols].values.astype(float)
    daly = row[cols].values.astype(float)
    m, b = np.polyfit(hdi, daly, 1)
    return m * row["HDI 2031"] + b


# run all four predictions into one table
df["HDI 2031"] = df.apply(predict_hdi_2031, axis=1)
df["DALY Comm 2031"] = df.apply(
    predict_daly_exp, axis=1, cols=["2001 DALY Com", "2011 DALY Com", "2021 DALY Com"]
)
df["DALY NCD 2031"] = df.apply(
    predict_daly_linear, axis=1, cols=["2001 DALY Noncom", "2011 DALY Noncom", "2021 DALY Noncom"]
)
df["DALY Injury 2031"] = df.apply(
    predict_daly_linear, axis=1, cols=["2001 DALY Inj", "2011 DALY Inj", "2021 DALY Inj"]
)

# save and print one combined summary without repeating HDI
results_cols = ["Area Name", "HDI 2031", "DALY Comm 2031", "DALY NCD 2031", "DALY Injury 2031"]
results = df[results_cols].copy()
results.to_csv("predictions_2031.csv", index=False)

print(
    results.round({
        "HDI 2031": 3,
        "DALY Comm 2031": 2,
        "DALY NCD 2031": 2,
        "DALY Injury 2031": 2,
    }).to_string(index=False)
)