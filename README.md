# DECA School Store Tools

Small Streamlit apps that accompany [Running and Scaling a DECA-Ready School Store](Running%20and%20Scaling%20a%20DECA-Ready%20School%20Store.pdf). The store tools forecast sales, flag low inventory, and build a profit and loss statement. Two separate apps cover personal budgeting and savings goals.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install streamlit pandas numpy
python -m streamlit run inventory_forecast_tool.py
```

Run the same command with a different `.py` file to open another tool. The forecast and inventory apps accept sales CSVs with `Date`, `SKU`, and `Quantity Sold` columns. The [inventory dashboard](multi_school_inventory_dashboard.py) uses a store ID to keep separate local CSV files for each store.
