import pandas as pd

orders = pd.read_csv('orders.csv')
print("Before:", len(orders))

# 1. Duplicates - order_id batti teeseyali
dup = orders.duplicated(subset=['order_id']).sum()
print("Duplicates removed:", dup)
orders = orders.drop_duplicates(subset=['order_id'])

# 2. Test orders teeseyali
orders = orders[orders['is_test'] == False]

# 3. City spelling fix
city_map = {
    'Hydrabad': 'Hyderabad', 'Hyderbad': 'Hyderabad', 'HYD': 'Hyderabad',
    'Banglore': 'Bengaluru', 'Bangalore': 'Bengaluru', 'BLR': 'Bengaluru',
    'Bombay': 'Mumbai', 'Madras': 'Chennai',
    'hyd': 'Hyderabad',
    'Hyd': 'Hyderabad',
'Gurgaon': 'Gurugram',
}
orders['city'] = orders['city'].str.strip().replace(city_map)
orders['city'] = orders['city'].str.title()

# 4. Time - UTC to IST
orders['created_at'] = pd.to_datetime(orders['created_at'], format='mixed', utc=True)
orders['created_at_ist'] = orders['created_at'].dt.tz_convert('Asia/Kolkata')
orders['hour'] = orders['created_at_ist'].dt.hour
orders['is_night'] = (orders['hour'] >= 0) & (orders['hour'] < 4)

# 5. Only DELIVERED and REFUNDED
orders = orders[orders['status'].isin(['DELIVERED', 'REFUNDED'])]

print("After:", len(orders))
print(orders['city'].value_counts())
print("Night orders:", orders['is_night'].sum())
orders.to_csv('orders_clean.csv', index=False)
print("Saved orders_clean.csv")