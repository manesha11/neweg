import pandas as pd
# from sklearn.linear_model import LinearRegression
# from sklearn.model_selection import train_test_split
# model=LinearRegression()
# df=pd.DataFrame({"Hours":[1,2,3,4,5,6,7],"Marks":[20,33,50,58,65,72,80]})
# x=df[["Hours"]]
# y=df["Marks"]
# x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
# model.fit(x_train,y_train)
# pred=model.predict(pd.DataFrame({"Hours":[8]}))
# print(pred)

# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
# model=LogisticRegression()
# data={
#   "hours":[1,2,3,4,5,6,7,8],
#   "results":["fail","fail","fail","pass","pass","pass","pass","pass"]
# }
# df=pd.DataFrame(data)
# x=df[["hours"]]
# y=df["results"]
# x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
# model.fit(x_train,y_train)
# var=pd.DataFrame({"hours":[9]})
# pred=model.predict(var)
# print(pred)

from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
model=KNeighborsClassifier(n_neighbors=2)
data=({"Hours":[1,2,3,4,5,6,7,9],"Result":[0,0,0,1,1,1,1,1]})
x=data["Hours"]
y=data["Result"]
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
model.fit=(x_train,y_train)
pred=model.predict(pd.DataFrame({"Hours":[8]}))
print(pred)