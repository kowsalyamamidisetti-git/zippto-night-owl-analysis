import pandas as pd, json
print(open('cost_sheet.json').read()[:2000])
print("---RIDER---")
print(pd.read_csv('cost_rider_by_hour.csv').to_string())
print("---EXPERIMENT---")
print(pd.read_csv('experiment_assignment.csv').head().to_string())
print(pd.read_csv('experiment_assignment.csv').columns.tolist())