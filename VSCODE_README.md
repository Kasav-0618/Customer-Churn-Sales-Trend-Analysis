# VS Code Quickstart Guide: E-Commerce Churn & Sales Analysis

This project is fully structured to run directly in **Visual Studio Code** on Windows, macOS, or Linux.

---

## Folder Structure in VS Code

```text
ecommerce_churn_sales_analysis/
│
├── ecommerce_churn_sales_analysis.ipynb   <-- Interactive Jupyter Notebook
├── analysis_pipeline.py                    <-- Standalone Python script
├── business_brief.md                       <-- One-page executive brief
├── requirements.txt                        <-- Python dependencies
├── run_setup.bat                           <-- 1-click Windows setup batch script
│
├── ecommerce_sales_raw.csv                 <-- Generated synthetic dataset
├── monthly_revenue_trends.csv              <-- Extracted monthly trend data
├── category_monthly_pivot.csv              <-- Category-level pivot table
├── customer_rfm_churn_segments.csv         <-- Customer-level Pareto & Churn table
│
└── visualizations/                         <-- Exported charts (PNG)
    ├── 01_monthly_revenue_trend.png
    ├── 02_category_revenue_contribution.png
    ├── 03_pareto_revenue_distribution.png
    └── 04_churn_status_breakdown.png
```

---

## 3 Quick Steps to Run in VS Code

### Step 1: Open the Folder in VS Code
Open your terminal (PowerShell or Command Prompt) and navigate to the project directory:
```powershell
cd C:\Users\lsk22\.gemini\antigravity\scratch\ecommerce_churn_sales_analysis
code .
```
*(Or launch VS Code, click **File -> Open Folder...**, and select `ecommerce_churn_sales_analysis`)*.

---

### Step 2: Install the Required VS Code Extensions
Make sure you have these extensions installed in VS Code (Press `Ctrl + Shift + X`):
1. **Python** (by Microsoft)
2. **Jupyter** (by Microsoft)

---

### Step 3: Run the Code

#### Option A: Run the Interactive Notebook (`.ipynb`)
1. In the VS Code file explorer on the left, click **`ecommerce_churn_sales_analysis.ipynb`**.
2. Click **Select Kernel** at the top right of the notebook editor.
3. Choose **Python Environments...** and select your Python 3 interpreter.
4. Click **Run All** (or press `Shift + Enter` on individual cells) to run each step and view the inline tables and charts.

#### Option B: Run the Full Python Script (`.py`)
1. In VS Code, open the built-in terminal (`Ctrl + ~`).
2. Run:
   ```powershell
   pip install -r requirements.txt
   python analysis_pipeline.py
   ```
3. All CSV summaries and PNG charts will be re-generated immediately inside the folder.

#### Option C: Windows 1-Click Setup (`run_setup.bat`)
Simply double-click `run_setup.bat` in File Explorer. It automatically builds a clean virtual environment, installs the packages, and executes the entire analysis pipeline.
