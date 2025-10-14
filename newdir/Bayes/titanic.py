from sklearn.metrics import accuracy_score, classification_report
from sklearn.naive_bayes import GaussianNB
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("Titanic-Dataset.csv")

df['Sex'] = df['Sex'].map({'male': 0, 'female': 1})
df.drop(['Name', 'Ticket', 'Fare', 'Cabin'], axis=1, inplace=True)
df['Embarked'] = df['Embarked'].map({'S': 1, 'C': 0})
df.dropna(subset=['Age', 'Embarked'],inplace=True)
print(df.isnull().sum())

X = df.drop(['Survived'], axis=1)
Y = df['Survived']
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.25, random_state=42)
model = GaussianNB()
model.fit(X_train, Y_train)

y_pred = model.predict(X_test)
print("Accuracy Score : ", accuracy_score(y_pred=y_pred, y_true=Y_test))
print("Classification report ", classification_report(y_pred=y_pred, y_true=Y_test))