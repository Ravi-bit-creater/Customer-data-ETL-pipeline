import random
import pandas as pd
from datetime import datetime, timedelta

first_names = ["Ravi", "Anita", "Karthik", "Divya", "John", "Priya", "Vijay", "Meena", "Arjun", "Sara"]
last_names = ["Kumar", "Sharma", "Rajan", "Menon", "Peter", "Iyer", "Das", "Nair", "Singh", "Ali"]
cities = ["Chennai", "Coimbatore", "Madurai", "Salem", "Trichy", "Erode"]
states = ["TN", "KA", "KL"]

def random_date():
    start = datetime(2020, 1, 1)
    end = datetime(2025, 1, 1)
    return start + timedelta(days=random.randint(0, (end-start).days))

data = []

for i in range(1, 1001):   # 1000 records
    first = random.choice(first_names)
    last = random.choice(last_names)

    # INTENTIONALLY DIRTY DATA (important for DE)
    email = f"{first.lower()}{random.randint(10,99)}@mail.com"
    phone = random.choice([None, f"9{random.randint(100000000,999999999)}"])
    age = random.choice([random.randint(18,60), None])
    city = random.choice(cities + [None])
    state = random.choice(states)
    loyalty = round(random.uniform(1, 10), 2)

    data.append([
        i,
        first,
        last,
        email,
        phone,
        age,
        city,
        state,
        random_date().strftime("%Y-%m-%d"),
        loyalty
    ])

df = pd.DataFrame(data, columns=[
    "customer_id","first_name","last_name","email",
    "phone","age","city","state","signup_date","loyalty_score"
])

df.to_csv("../data/customers_raw.csv", index=False)

print("RAW DATA GENERATED: 1000 records")