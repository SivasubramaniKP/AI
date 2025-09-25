from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split

data = load_wine()
print(data.feature_names)

x, y = data.data, data.target

X_train, X_test, Y_train, Y_test = train_test_split(x, y, test_size=0.2, random_state=31)
from sklearn.naive_bayes import GaussianNB
model = GaussianNB()

model.fit(X_train, Y_train)

Y_pred = model.predict(X_test)

from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay

print(f"Accuracy score : {accuracy_score(Y_test, Y_pred)}")
cm = confusion_matrix(Y_test, Y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=data.target_names)
import matplotlib.pyplot as plt
disp.plot()
plt.show()