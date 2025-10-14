import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

df = pd.read_csv("spam_ham_dataset.csv")

from sklearn.model_selection import train_test_split

X_train, X_test, Y_train, Y_test = train_test_split(df['text'], df['label_num'], test_size=0.25, random_state=42)

from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

vectorizer = TfidfVectorizer(stop_words="english", max_features=5000)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)


model = MultinomialNB()
model.fit(X_train_tfidf, Y_train)

y_pred = model.predict(X_test_tfidf)

print("Accuracy " , accuracy_score(Y_test, y_pred))
print("Classification score " , classification_report(Y_test, y_pred))


user = input()
sample = [ user ]
user_transformed = vectorizer.transform(sample)
print(model.predict(user_transformed)[0])
