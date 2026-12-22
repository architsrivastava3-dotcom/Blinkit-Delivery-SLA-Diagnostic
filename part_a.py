import sys
sys.path.insert(0, ".")
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

CLUSTERS = {'andheri':'Andheri','andheri w':'Andheri','powai':'Powai','thane':'Thane','koramangala':'Koramangala','kormangala':'Koramangala','whitefield':'Whitefield','white field':'Whitefield','hsr':'HSR Layout','hsr layout':'HSR Layout'}

def cluster_name(s):
    return CLUSTERS[s.strip().lower()]

def category_name(s):
    return s.strip().lower().replace(' and ', ' & ').title()

def hour_from_ts(s):
    return int(s[11:13])

def band_from_hour(h):
    if h <= 10: return 'Morning'
    if h <= 14: return 'Lunch'
    if h <= 18: return 'Afternoon'
    return 'Evening'

def clean_orders():
    raw = load_csv('data/orders_raw.csv')
    fingerprint = {'orders_raw.csv rows':len(raw),'sum of items':int(raw['items'].sum()),'sum of store_id':int(raw['store_id'].sum())}
    with open('outputs/fingerprint.txt','w') as f:
        for k,v in fingerprint.items(): f.write(f'{k} = {v}\n')
    df = drop_exact_duplicates(raw).copy()
    results = {'raw_rows':len(raw),'duplicate_rows':len(raw)-len(df),'rows_after_dedupe':len(df),
        'blank_delivery_min':int(df['delivery_min'].isna().sum()),
        'impossible_delivery':int((df['delivery_min']>90).sum()),
        'impossible_distance':int((df['distance_km']>10).sum()),
        'distinct_cluster_spellings_before':count_distinct(df['cluster']),
        'distinct_category_spellings_before':count_distinct(df['category'])}
    median_delivery = df.loc[df['delivery_min']<=90,'delivery_min'].median()
    median_distance = df.loc[df['distance_km']<=10,'distance_km'].median()
    df['cluster'] = df['cluster'].map(cluster_name)
    df['category'] = df['category'].map(category_name)
    results['distinct_cluster_after']=count_distinct(df['cluster'])
    results['distinct_category_after']=count_distinct(df['category'])
    results['median_valid_delivery']=float(median_delivery)
    results['median_valid_distance']=float(median_distance)
    df.loc[df['delivery_min']>90,'delivery_min']=median_delivery
    df.loc[df['distance_km']>10,'distance_km']=median_distance
    df=df.dropna(subset=['delivery_min']).copy()
    df['order_date']=pd.to_datetime(df['order_ts']).dt.normalize()
    df['order_hour']=df['order_ts'].map(hour_from_ts)
    df['band']=df['order_hour'].map(band_from_hour)
    df['on_time']=(df['delivery_min']<=10).astype(int)
    df['on_time_strict']=(df['delivery_min']<10).astype(int)
    df['fruits_veg']=(df['category']=='Fruits & Vegetables').astype(int)
    df['evening_peak']=(df['band']=='Evening').astype(int)
    results.update({'rows_clean':len(df),'distinct_order_dates':count_distinct(df['order_date']),
      'orders_mumbai':int((df['city']=='Mumbai').sum()),'orders_bengaluru':int((df['city']=='Bengaluru').sum()),
      'on_time_pct':float(df['on_time'].mean()*100),'on_time_pct_strict':float(df['on_time_strict'].mean()*100),
      'mean_delivery_min':float(df['delivery_min'].mean()),'median_delivery_min':float(df['delivery_min'].median()),
      'fruits_veg_orders':int(df['fruits_veg'].sum()),'evening_peak_orders':int(df['evening_peak'].sum())})
    return df,results

def write_results(path, values):
    with open(path,'w') as f:
        for key,value in values.items(): f.write(f'{key} = {fmt(value)}\n')

if __name__=='__main__':
    _, results=clean_orders()
    write_results('outputs/part_a_results.txt',results)
