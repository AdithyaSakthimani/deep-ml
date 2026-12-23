import pandas as pd


def select_orders(df, countries, low, high):
    """Return order_id, country, amount for the orders that pass the rule."""
    df = df[df["country"].isin(countries) &  ( 
        (df['vip'] == True )  | ((df['amount']<= high) &  (df['amount'] >= low) ) 
    )]
    df = df[["order_id" , "country" , "amount"]]
    return df
