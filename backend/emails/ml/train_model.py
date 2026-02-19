import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


# Sample training dataset (you can expand later)
texts = [

    # Complaints
    "I am unhappy with your service",
    "This issue is unacceptable",
    "Your product is not working",
    "I am not satisfied with the response",
    "This needs immediate resolution",

    # Meetings
    "Please schedule a meeting tomorrow",
    "Let us arrange a call",
    "Can we meet next week?",
    "I would like to discuss this in a meeting",

    # Requests
    "Can you send the requested document?",
    "Please provide the details",
    "Kindly share the report",
    "I need the invoice copy",

    # Followups
    "Following up on my previous email",
    "Just checking in on this",
    "Any update on this matter?",
    "I wanted to follow up regarding this",

    # Job
    "I would like to apply for the job position",
    "Please consider my resume",
    "I am applying for the role"
]

labels = [

    # Complaints
    "complaint",
    "complaint",
    "complaint",
    "complaint",
    "complaint",

    # Meetings
    "meeting",
    "meeting",
    "meeting",
    "meeting",

    # Requests
    "request",
    "request",
    "request",
    "request",

    # Followups
    "followup",
    "followup",
    "followup",
    "followup",

    # Job
    "job",
    "job",
    "job"
]



# Vectorize
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

# Train classifier
model = LogisticRegression()
model.fit(X, labels)

# Save model and vectorizer
with open("emails/ml/vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

with open("emails/ml/classifier.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved successfully!")
