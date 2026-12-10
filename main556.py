import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn import metrics
columns = ["sepal_length", "sepal_width", "petal_length", "petal_width", "species"]
data = pd.read_csv("C:/Users/leono/AppData/Local/Temp/e7ed53c4-5522-4367-b626-f1586fc0485c_iris.zip.85c/iris.data",header=None,names=columns)

print(data.head())
print(data.info())

data["species"] = data["species"].replace({"Iris-setosa":0, "Iris-versicolor":1, "Iris-virginica":2}).astype(int)

Y = data["species"]

X = data.drop("species", axis = 1)
print(X.head())

X_train , X_test , Y_train , Y_test = train_test_split(X,Y,test_size = 0.2 , random_state = 1)


print(X_train.shape)
print(X_test.shape)

model = DecisionTreeClassifier(max_depth = 3 , random_state=1)

model.fit(X_train,Y_train)

predictions = model.predict(X_test)

print("accuracy",metrics.accuracy_score(predictions,Y_test))