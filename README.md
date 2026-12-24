# India HDI & DALY Projections (2001–2031)

Python script that projects 2031 Human Development Index (HDI) and Disability-Adjusted Life Years (DALYs) across India and 28 states/Union Territories using 2001, 2011, and 2021 data.

## Files
- `India_Data_Total_Data_Sheet.csv`: Historical HDI, DALY, and gender ratio dataset aligned with the projection models.
- `predict.py`: Runs the projections and outputs a combined summary table to `predictions_2031.csv`.
- `requirements.txt`: Required Python packages (`numpy`, `pandas`).

## Models
- **HDI 2031:** Linear regression on 2001, 2011, and 2021 HDI.
- **Communicable DALY 2031:** Log-linear (exponential decay) regression against HDI, capped at 2021 values when HDI improves.
- **NCD & Injury DALY 2031:** Linear regression against HDI.

## How to run
```bash
pip install -r requirements.txt
python predict.py
