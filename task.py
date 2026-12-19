import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
model=LinearRegression()
df=pd.read_csv("D:\Data\Desktop\html\matplot\ml\hours_studied_dirty_dataset.csv.xls")
print(df)
print(df.isnull().sum())
df['Hours_Studied']=df['Hours_Studied'].replace('eight',8)
df['Hours_Studied']=df['Hours_Studied'].replace('4 hours',4)
df['Hours_Studied']=df['Hours_Studied'].fillna(4.5)
df['Hours_Studied'] = pd.to_numeric(df['Hours_Studied'], errors='coerce')
df['Marks'] = pd.to_numeric(df['Marks'], errors='coerce')
print(df)
res= df[(df['Hours_Studied'] >= 0) &(df['Marks'].between(0, 100))]
print(res)
x=df[["Hours_Studied"]]
y=df["Marks"]
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
model.fit(x_train,y_train)
pred = model.predict(pd.DataFrame({"Hours_Studied": [10]}))
print(pred)