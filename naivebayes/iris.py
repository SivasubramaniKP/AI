from sklearn.datasets import load_iris

import pandas as pd

data = load_iris()

X = data.data
Y = data.target

df = pd.DataFrame(X, columns=data.feature_names)
df["target"] = Y

from sklearn.model_selection import train_test_split
X_train, X_test, Y_train, Y_test = train_test_split(X,Y, test_size=0.3 , random_state=148)

from sklearn.naive_bayes import GaussianNB
model = GaussianNB()

model.fit(X_train, Y_train)

y_pred = model.predict(X_test)

from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import seaborn as sns
import matplotlib.pyplot as plt

print("Accuracy:", accuracy_score(Y_test, y_pred))
print(classification_report(Y_test, y_pred))

# Confusion matrix
cm = confusion_matrix(Y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=data.target_names, yticklabels=data.target_names)
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

print(df)