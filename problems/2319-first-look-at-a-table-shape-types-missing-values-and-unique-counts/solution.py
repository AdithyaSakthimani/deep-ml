import pandas as pd


def first_look(df):
    """Return (shape, summary) where summary has one row per column of df."""
    sum_dict = {}

    sum_dict["column"] = df.columns
    sum_dict["dtype"] = [dt.name for dt in df.dtypes]
    sum_dict["missing"] = df.isnull().sum()
    sum_dict["unique"] = df.nunique()
    summary = pd.DataFrame(sum_dict)
    return ( df.shape , summary)  
