import pandas as pd
import numpy as np
members = pd.DataFrame({
    "age": [25, 32, 28, 45, 32, 38, 29, 25],
    "plan": ["Basic", "Premium", "Basic", "Premium",
             "Premium", "Basic", "Premium", "Basic"],
    "visits_per_week": [3, 5, np.nan, 4, 5, np.nan, 6, 3],
    "renewed": [0, 1, 0, 1, 1, 0, 1, 0],
})
print(members.isna().sum())
members["visits_per_week"] = members["visits_per_week"].fillna(
    members["visits_per_week"].median()
)
members = members.drop_duplicates()
print("Shape after cleaning:", members.shape)
members["plan"] = members["plan"].map({"Basic": 0, "Premium": 1})
X = members.drop("renewed", axis=1)
y = members["renewed"]
print("X:", X.to_numpy().shape, "y:", y.to_numpy().shape)
print(X.to_numpy()[:2])
print(members["renewed"].value_counts())