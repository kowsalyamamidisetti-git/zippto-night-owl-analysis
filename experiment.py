import pandas as pd
df = pd.read_csv('orders_clean.csv', parse_dates=['created_at_ist'])
exp = pd.read_csv('experiment_assignment.csv')
df = df.merge(exp, on='customer_id', how='left')
# Only after launch 28 Sep
df = df[df['created_at_ist'] >= '2026-09-28']
print(df.groupby('experiment_group')['customer_id'].nunique())
print(df.groupby('experiment_group').agg(orders=('order_id','count'), AOV=('gmv','mean'), conversion=('customer_id','nunique')))
print(df.groupby(['experiment_group','is_night']).size())