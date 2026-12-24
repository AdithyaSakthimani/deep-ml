import pandas as pd

def solution(df):
    df['group_avg'] = df.groupby('group')['value'].transform('mean')
    # ndf['group_avg'] = ndf.mean(axis = 0 )
    return df