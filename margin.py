import pandas as pd
df = pd.read_csv('orders_clean.csv', parse_dates=['created_at_ist'])
rider = pd.read_csv('cost_rider_by_hour.csv')
df['hour'] = df['created_at_ist'].dt.hour
df = df.merge(rider, on='hour', how='left')
df = df[df['status']=='DELIVERED']
df['net'] = df['gmv'] - df['discount']
df['margin'] = df['net']*0.22 + df['delivery_fee'] - df['rider_cost_per_order'] - 7
print(df.groupby('is_night')['margin'].mean())
print(df.groupby(['city','is_night'])['margin'].mean())