import matplotlib.pyplot as plt

def plot_prices(df):
    """
    Plot crypto price over time
    Params:
        df: DataFrame with 'Time' and 'Price' columns
    """
    plt.figure(figsize=(10, 5))
    plt.plot(df['Time'], df['Price'], marker='o')
    plt.title('Crypto Price Over Time')
    plt.xlabel('Time')
    plt.ylabel('Price (USD)')
    plt.grid(True)
    plt.show()
