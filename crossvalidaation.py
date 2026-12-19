from sklearn.datasets import load_breast_cancer
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_val_score
data=load_breast_cancer()
x=data.data
y=data.target
model=DecisionTreeClassifier(max_depth=3,random_state=42)
scores=cross_val_score(model,x,y,cv=5,scoring="accuracy")
print("Individual score:",scores)