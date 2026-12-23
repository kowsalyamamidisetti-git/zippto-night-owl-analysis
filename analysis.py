import pandas as pd
df = pd.read_csv('orders_clean.csv', parse_dates=['created_at_ist'])

# Q1 - Total delivered
delivered = df[df['status']=='DELIVERED']
print("Q1 Delivered:", len(delivered))

# Q2 - City wise Net GMV
df['net_gmv'] = df['gmv'] - df['discount']
print(df.groupby('city')['net_gmv'].sum().sort_values(ascending=False))

# Q3 - Since launch 28 Sep 2026, night %
launch = df[df['created_at_ist'] >= '2026-09-28']
print("Q3 Night % since launch:", launch['is_night'].mean()*100)

# Q4 - AOV Night vs Day
print(df.groupby('is_night')['net_gmv'].mean())

# Q5 - On-time % Night vs Day
df['on_time'] = df['delivered_minutes'] <= df['promised_minutes']
print(df.groupby('is_night')['on_time'].mean()*100)

# Q9 - Refund rate Night vs Day
df['is_refund'] = df['status']=='REFUNDED'
print(df.groupby('is_night')['is_refund'].mean()*100)

# Q8 - Night repeat rate
night_users = df[df['is_night']].groupby('customer_id').size()
print("Q8 Night repeat %:", (night_users>=2).mean()*100)