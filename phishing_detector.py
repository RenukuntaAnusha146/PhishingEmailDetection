import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

print("Phishing Email Detection")

data = pd.read_csv("emails.csv")

x = data["text"]
y = data["label"]

vectorizer = CountVectorizer()
x_vector = vectorizer.fit_transform(x)

model = MultinomialNB()
model.fit(x_vector, y)

email = input("Enter an email message: ")

email_vector = vectorizer.transform([email])

result = model.predict(email_vector)

print()

if result[0] == "phishing":
    print("Result: Phishing Email")
else:
    print("Result: Safe Email")