import pickle


# Load model and vectorizer
with open("emails/ml/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

with open("emails/ml/classifier.pkl", "rb") as f:
    model = pickle.load(f)


def classify_intent(text):
    X = vectorizer.transform([text])
    prediction = model.predict(X)[0]
    return prediction
