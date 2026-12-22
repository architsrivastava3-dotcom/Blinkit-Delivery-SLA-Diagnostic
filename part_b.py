import sys
sys.path.insert(0, ".")
from helpers import welch_test
from part_a import clean_orders, write_results

def aggregate(df, key):
    g=df.groupby(key)
    table=__import__('pandas').DataFrame({'orders':g['on_time'].count(),'on_time_pct':g['on_time'].mean()*100,'mean_delivery_min':g['delivery_min'].mean()})
    return table.sort_values('on_time_pct',ascending=True,kind='stable')

def main():
    df,_=clean_orders()
    df['cell']=df['cluster']+' | '+df['band']
    tables={key:aggregate(df,key) for key in ['cell','band','category','cluster']}
    tables['cell']=tables['cell'][tables['cell']['orders']>=150]
    for key,table in tables.items(): table.to_csv(f'outputs/part_b_{key}_table.csv',index_label=key,float_format='%.4f')
    cell=tables['cell']; names=list(cell.index[:3]); fourth=cell.index[3]
    r={'cells_with_150_or_more':len(cell)}
    for i,name in enumerate(names,1):
        r[f'bottleneck_{i}']=name;r[f'bottleneck_{i}_on_time_pct']=float(cell.loc[name,'on_time_pct'])
    r['fourth_lowest_cell']=fourth;r['fourth_lowest_on_time_pct']=float(cell.loc[fourth,'on_time_pct'])
    for key in ['band','category','cluster']:
        name=tables[key].index[0];r[f'lowest_{key}']=name;r[f'lowest_{key}_on_time_pct']=float(tables[key].loc[name,'on_time_pct'])
    selected=df['cell'].isin(names)
    r['bottleneck_orders']=int(selected.sum())
    tests=[(df.loc[~selected,'delivery_min'],df.loc[selected,'delivery_min']),
           (df.loc[df['cluster']=='Thane','delivery_min'],df.loc[df['cluster']=='Powai','delivery_min'])]
    for i,(a,b) in enumerate(tests,1):
        ma,mb,t,dof,p=welch_test(a,b)
        for suffix,val in zip(['mean_a','mean_b','t','df','p_one_tail','reject_h0'],[ma,mb,t,dof,p,p<0.05]):r[f'test{i}_{suffix}']=val
    write_results('outputs/part_b_results.txt',r)
if __name__=='__main__':main()
