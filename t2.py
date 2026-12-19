import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
model=LogisticRegression()
df=pd.read_csv("data.csv")
print(df)
x=df[["Hours_Studied"]]
y=df["Result"]

# print(x)
# print(y)

X_train, X_test, Y_train, Y_test = train_test_split(
  x, y, test_size=0.2, random_state=42
)
model.fit(X_train, Y_train)
pred = model.predict(pd.DataFrame({"Hours_Studied": [11]}))
print(pred)