import pandas as pd
import matplotlib.pyplot as plt
dataset = pd.read_csv("matblock/anyname.csv")

print(dataset)
x = dataset["Mark"]
bins = [ 0,10,20,30,40,50,60,70,80,90,100]


plt.hist(x, bins=bins, histtype='bar', edgecolor='black')
plt.xlabel("age")
plt.ylabel("Number of People")
plt.title("Histogram of Ages")
plt.show()

