import pandas as pd
import numpy as np
from sqlalchemy import create_engine
import os

def transform(raw):
    df = raw.copy()
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace('-', '_')
    required = ['order_date','region','category','sales','profit']
    if not set(required).issubset(df.columns):
        raise ValueError('Required columns: '+', '.join(required))
    df = df.drop_duplicates()
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    for col in ['sales','profit']:
        df[col] = pd.to_numeric(df[col], errors='coerce').replace([np.inf,-np.inf], np.nan)
    df = df.dropna(subset=['order_date','sales','profit'])
    for col in ['region','category']:
        df[col] = df[col].fillna('Unknown').astype(str).str.strip().replace('', 'Unknown')
    df = df[df.sales >= 0].copy()
    df['month'] = df.order_date.dt.strftime('%Y-%m')
    return df

def load(df, url=None):
    engine = create_engine(url or os.getenv('DATABASE_URL','sqlite:///retail.db'))
    df[['order_date','region','category','sales','profit','month']].to_sql('sales',engine,if_exists='replace',index=False)
    return engine

if __name__ == '__main__':
    import argparse
    p=argparse.ArgumentParser(); p.add_argument('csv',nargs='?',default='data/sample.csv'); args=p.parse_args()
    df=transform(pd.read_csv(args.csv)); load(df); df.to_csv('cleaned_sales.csv',index=False); print(f'Loaded {len(df)} rows')
