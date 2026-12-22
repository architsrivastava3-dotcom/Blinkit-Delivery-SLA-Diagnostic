import sys
sys.path.insert(0, ".")
from helpers import ols_report
from part_a import clean_orders, write_results

def main():
    df,a=clean_orders()
    predictors=['items','distance_km','evening_peak','fruits_veg','riders_per_open_order']
    corr=df[predictors].corr()
    full,full_r2,_=ols_report(df[predictors],df['delivery_min'])
    final_predictors=predictors[:-1]
    table,r2,n=ols_report(df[final_predictors],df['delivery_min'])
    table.to_csv('outputs/part_c_regression.csv',index_label='term',float_format='%.4f')
    r={'corr_riders_evening_peak':float(corr.loc['riders_per_open_order','evening_peak']),
       'corr_items_distance':float(corr.loc['items','distance_km']),
       'full_model_r2':float(full_r2),'full_model_coef_evening_peak':float(full.loc['evening_peak','coef']),
       'full_model_coef_riders':float(full.loc['riders_per_open_order','coef']),
       'model_n':int(n),'model_r2':float(r2)}
    for term in table.index:
        r[f'coef_{term}']=float(table.loc[term,'coef']);r[f'p_{term}']=float(table.loc[term,'p_value'])
    fixes={'evening_peak_capacity':r['coef_evening_peak']*a['evening_peak_orders'],
           'fruits_veg_picking':r['coef_fruits_veg']*a['fruits_veg_orders'],
           'shorter_radius_0_5km':r['coef_distance_km']*0.5*n}
    for i,(name,saved) in enumerate(sorted(fixes.items(),key=lambda pair:-pair[1]),1):
        r[f'fix_rank_{i}']=name;r[f'fix_rank_{i}_minutes_saved']=float(saved)
    def prediction(row):
        return float(table.loc['intercept','coef'])+sum(float(table.loc[k,'coef'])*row[k] for k in final_predictors)
    df['prediction']=df.apply(prediction,axis=1)
    df['residual']=df['delivery_min']-df['prediction']
    residual=df.groupby('cluster')['residual'].mean().sort_values(ascending=False,kind='stable')
    residual.to_csv('outputs/part_c_residual_by_cluster.csv',index_label='cluster',float_format='%.4f')
    r['clusters_flagged_residual_gt_0_5']='; '.join(sorted(residual[residual>0.5].index)) or 'none'
    r['top_residual_cluster']=residual.index[0]
    r['top_residual_cluster_mean']=float(residual.iloc[0])
    write_results('outputs/part_c_results.txt',r)
if __name__=='__main__':main()
