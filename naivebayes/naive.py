import pandas as pd
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report

train_df = pd.read_csv("train.csv")
test_df = pd.read_csv("test.csv")

features = [ "Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked" ]

train_df = train_df[features+["Survived"]]
test_df = test_df[features]


train_df["Age"].fillna(train_df["Age"].median(), inplace=True)
train_df["Fare"].fillna(train_df["Fare"].median(), inplace=True)
train_df["Embarked"].fillna(train_df["Embarked"].mode()[0], inplace=True)

train_df = pd.get_dummies(train_df, columns=["Sex", "Embarked"], drop_first=True)
test_df = pd.get_dummies(test_df, columns=["Sex", "Embarked"], drop_first=True)


X_train = train_df.drop("Survived", axis=1)
Y_train = train_df["Survived"]

X_test = test_df
Y_test = test_df["Survived"]

model = GaussianNB()
model.fit(X_train, Y_train)

Y_pred = model.predict(X_test)

print(accuracy_score(Y_test, Y_pred))
print(classification_report(Y_test, Y_pred))