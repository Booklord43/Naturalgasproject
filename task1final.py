from scipy.interpolate import interp1d
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.holtwinters import ExponentialSmoothing

df=pd.read_csv("Nat_Gas.csv")



df["Dates"] = pd.to_datetime(df["Dates"], format="%m/%d/%y")
def buildinterpolation_model(data):
    """data["Dates"] = pd.to_datetime(data["Dates"], format="%m/%d/%y")"""
    x = data["Dates"].map(pd.Timestamp.toordinal)
    y=data["Prices"]
    model=interp1d(x,y)
    return model

def build_forecast_model():
    forecast_model=ExponentialSmoothing(
        df["Prices"],
        trend="add",
        seasonal="add",
        seasonal_periods=12
    )
    fit=forecast_model.fit()
    future_prices=fit.forecast(12)
    future_dates= pd.date_range(
        start=df["Dates"].iloc[-1]+ pd.offsets.MonthEnd(1),
        periods=12,
        freq="ME"
    )
    future_df=pd.DataFrame({
        "Dates": future_dates,
        "Prices":future_prices
    })
    return future_df



future_df=build_forecast_model()

combined_df = pd.concat([
    df[["Dates", "Prices"]],
    future_df
    ], ignore_index=True)
combined_interp_model=buildinterpolation_model(combined_df)


def estimate_price(date):
    date=pd.Timestamp(date)
    """Octover 15 2024 edge case encountered-made it combined dataframe"""
    

    if date<combined_df["Dates"].iloc[0] :
        raise ValueError("Past data unavaible")
   
        
    elif date>combined_df["Dates"].iloc[-1]:
        raise ValueError("Date must be between 2020-10-31 and 2025-09-30")
    date_number=date.toordinal()
    price=combined_interp_model(date_number)
               
    return( float(price))

def plot_graph():
    plt.figure(figsize=(12,6))
    plt.plot(df["Dates"], df["Prices"], label="Historical")
    plt.plot(future_df["Dates"], future_df["Prices"], "--", label="Forecast")
    plt.xlabel("Date")
    plt.ylabel("Natural Gas price")
    plt.title("Natural Gas prices including forecast")
    plt.grid(True)
    plt.show()
# Everything below is only for testing
if __name__ == "__main__": 
    estimating=input("Enter date (YYYY-MM-DD)")
    try:
        print(estimate_price(estimating))
        plot_graph()
    except ValueError as e:
        print(e)


