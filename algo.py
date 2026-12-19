import pandas as pd
from sklearn.naive_bayes import BernoulliNB
from sklearn.model_selection import train_test_split
model=BernoulliNB()
df=pd.read_csv("D:\Data\Downloads\dataset_50_rows.csv.xls")
x=df[["Free_Word","Win_Word","Prize_Word","Suspicious_Link","Attachment"]]
y=df["Email_Type"]
X_train, X_test, Y_train, Y_test = train_test_split(x, y, test_size=0.2, random_state=42)
model.fit(X_train, Y_train)

pred = model.predict(pd.DataFrame({"Free_Word":[0],"Win_Word":[0],"Prize_Word":[1],"Suspicious_Link":[1],"Attachment":[0]}))
print(pred)