# Sales Data Analysis and Visualization Dashboard

## 1. Requirements
- Windows
- Python 3.13
- VS Code

## 2. Open the project
Extract this ZIP file. In VS Code choose **File > Open Folder** and select
`sales_data_visualization_project`.

## 3. Create and activate a virtual environment
Open the VS Code terminal (**Terminal > New Terminal**) and run:

```powershell
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this once in the same terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

If `py -3.13` is not recognized, try:
```powershell
python -m venv .venv
```

## 4. Install packages
```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 5. Run the dashboard
```powershell
python -m streamlit run app.py
```
Streamlit should open the dashboard in your browser. If it does not, copy the
Local URL shown in the terminal (usually http://localhost:8501) into your browser.

## 6. Project structure
```text
sales_data_visualization_project/
|-- app.py
|-- requirements.txt
|-- README.md
|-- data/
    |-- sales_data.csv
```

## 7. Dataset columns
Order_ID, Date, Product, Category, Region, Quantity, Unit_Price, Revenue,
Cost, Profit.

The included CSV is sample/demo data generated for this project. For real data,
replace it with a CSV that has the same column names.

## 8. What the dashboard displays
- KPI cards: total revenue, total profit, order count, units sold
- Monthly revenue line chart
- Product revenue bar chart
- Category revenue pie chart
- Regional profit bar chart
- Automatically generated business insights
- Filter controls and CSV download

## Troubleshooting
- Activate the virtual environment before installing/running.
- If Streamlit is not found, run `python -m pip install streamlit`.
- If a package installation fails, check that the terminal shows `(.venv)` and
  run `python -m pip install -r requirements.txt` again.
- Keep the `data` folder beside `app.py`; do not move the CSV by itself.
