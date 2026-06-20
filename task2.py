import pandas as pd
from task1final import estimate_price
def create_event_list(injection_dates,withdrawal_dates,volumes):
    events=[]

    for injection_date,withdrawal_date,volume in zip(injection_dates,withdrawal_dates,volumes):
        injection_date = pd.Timestamp(injection_date)

        withdrawal_date = pd.Timestamp(withdrawal_date)
        events.append((injection_date,"inject",volume ))
        events.append((withdrawal_date, "withdraw", volume))
    events.sort()
    return events

def validate_storage_constraints(events,max_storage):
    current_storage=0
    for datee,action,volume in events:
        if action=="inject":
            if (current_storage+volume)<=max_storage:
                current_storage+=volume
            else:
                return False
        elif action=="withdraw":
            if (current_storage-volume)>=0:
                current_storage-=volume
            else:
                return False
    return True

def price_contract(injection_dates,withdrawal_dates,volumes,storage_cost,injection_rate,
    withdrawal_rate):
    total_profit=0
    for inj_date,with_date,volume in zip(injection_dates,withdrawal_dates,volumes):
        buy_price=estimate_price(inj_date)
        sell_price=estimate_price(with_date)
        inj_date = pd.Timestamp(inj_date)
        with_date = pd.Timestamp(with_date)
        days=(with_date-inj_date).days
        total_storage_cost=days*storage_cost*volume
        print(f"Buy Price: {buy_price}")
        print(f"Sell Price: {sell_price}")
        print(f"Days: {days}")
        print(f"Storage Cost: {total_storage_cost}")
        profit= sell_price*volume- total_storage_cost-buy_price*volume
        total_profit+=profit
        print(f"Profit: {profit}\n")
    return total_profit

injection_dates = [
    "2024-01-01",
    "2024-03-01"
]

withdrawal_dates = [
    "2024-04-01",
    "2024-06-01"
]

volumes = [
    1000,
    2000
]

max_storage = 5000
storage_cost = 0.01      # $0.01 per MMBtu per day

injection_rate = 1000
withdrawal_rate = 1000
events = create_event_list(
    injection_dates,
    withdrawal_dates,
    volumes
)

if validate_storage_constraints(events, max_storage):

    value = price_contract(
        injection_dates,
        withdrawal_dates,
        volumes,
        storage_cost,injection_rate,withdrawal_rate
    )

    print(value)

else:

    print("Invalid contract.")
 # Note:
# Injection and withdrawal rates are included as parameters for future, but haven't been simulated