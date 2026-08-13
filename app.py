import pandas as pd
from sklearn.datasets import load_iris
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['target'] = iris.target
print(df.head())
print(df.shape)
# If using your own CSV file instead:
# df = pd.read_csv("your_dataset.csv")