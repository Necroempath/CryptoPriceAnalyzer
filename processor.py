import pandas as pd

def process_prices(price_list, timestamps):
    """
    Convert raw price data into pandas DataFrame
    Params:
        price_list: list of float
        timestamps: list of datetime or str
    Returns:
        DataFrame with columns ['Time', 'Price']
    """
    df = pd.DataFrame({'Time': timestamps, 'Price': price_list})
    df['Time'] = pd.to_datetime(df['Time'])
    return df
