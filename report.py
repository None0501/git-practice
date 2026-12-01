import pandas as pd
df = pd.read_csv('../../datasets/sales_clean.csv', encoding='utf-8')
print(df['金额'].sum(),df['订单号'].count())
