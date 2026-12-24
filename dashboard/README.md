# Power BI fraud intelligence dashboard

Independent banking portfolio simulation | Dianca Jones

## Build
1. Generate and validate the synthetic data using the repository instructions. Import the records and separate evaluation labels into MySQL.
2. Execute export_dashboard.sql and export the result grid as dashboard_data.csv. Alternatively, use the provided local aggregated CSV generated from the synthetic dataset.
3. In Power BI Desktop import dashboard_data.csv and reference_metrics.csv using Get Data > Text/CSV. Name the main table DashboardData. Set transactions and simulated_fraud_label to whole numbers, amount_usd to fixed decimal, and month to text (YYYY-MM).
4. Import powerbi-theme.json under View > Themes > Browse for themes.
5. Create the following DAX measures individually (New measure):

```dax
Total Transactions = SUM(DashboardData[transactions])
Simulated Fraud = CALCULATE([Total Transactions], DashboardData[simulated_fraud_label] = 1)
Legitimate Transactions = CALCULATE([Total Transactions], DashboardData[simulated_fraud_label] = 0)
Fraud Rate = DIVIDE([Simulated Fraud], [Total Transactions])
Transaction Value = SUM(DashboardData[amount_usd])
Simulated Fraud Value = CALCULATE([Transaction Value], DashboardData[simulated_fraud_label] = 1)
```

Format Fraud Rate as percentage and values as USD. Build KPI cards for total transactions, simulated fraud, fraud rate, and simulated fraud value. Add a monthly line chart (month and Simulated Fraud), a channel bar chart (channel and Simulated Fraud), and a scenario bar chart (scenario_type and Simulated Fraud, exclude legitimate). Add month, channel and segment slicers. Put the reference metrics on a separate page, clearly labeled local preliminary testing, with no relationship to DashboardData.

## Dataset totals
50,000 transactions; 7,000 simulated fraud; 43,000 legitimate; 14% simulated prevalence. Total payment value $116,431,117.36; simulated fraud-labeled payment value $67,680,931.90. These amounts are neither actual financial losses nor prevented losses. December is partial.

## Status
Dashboard data and setup are available; a native Power BI PBIX has not been built or verified. Live MySQL execution remains pending. Reference metrics are preliminary calculations, not verified MySQL results. No employer data or policy is represented.
