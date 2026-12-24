import pandas as pd
import numpy as np


def add_order_columns(df, country_names):
    """Return a copy of df with the columns total, size and country added."""
    dct = {'order_id':None ,'quantity' : None , 'unit_price' : None ,
    'country_code' : None ,    'total' : [ ] , 'size' : [] , 'country' : []}
    dct['order_id'] = df['order_id'].copy()
    dct['quantity'] = df['quantity'].copy()
    dct['unit_price'] = df['unit_price'].copy()
    dct['country_code'] = df['country_code'].copy()
    x , y = df.shape
    for i in range ( x ) : 
        dct['total'].append((df['quantity'].iloc[i]) * (df['unit_price'].iloc[i]))
        if dct['total'][i] < 100  : 
            dct['size'].append('small')
        else : 
            dct['size'].append('large')
        dct['country'].append((
            country_names.get(
            df['country_code'].iloc[i] 
          , "Other") ))
    ndf = pd.DataFrame(dct)
    return ndf
