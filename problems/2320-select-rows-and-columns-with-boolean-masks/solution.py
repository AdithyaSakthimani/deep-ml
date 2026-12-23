import pandas as pd


def select_orders(df, countries, low, high):
    """Return order_id, country, amount for the orders that pass the rule."""
    n_dict = { 'order_id' : [] , "country" : [] , 'amount' : []  }
    for i , d in enumerate(df['country']) : 
        if (d in countries )  :
            if ((df['amount'].iloc[i] <= high and df['amount'].iloc[i] >= low ) or df['vip'].iloc[i] == True )  :  
                n_dict["order_id"].append(df["order_id"].iloc[i])
                n_dict["country"].append(d)
                n_dict["amount"].append(df['amount'].iloc[i])
    ndf = pd.DataFrame(n_dict)
    return ndf
