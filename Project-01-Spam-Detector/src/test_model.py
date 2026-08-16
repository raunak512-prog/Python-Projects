import joblib
from setuptools.build_meta import prepare_metadata_for_build_editable

model = joblib.load("../spam_model.pkl")
vectorizer = joblib.load("../tfidf_vectorizer.pkl")


test_messages =  [
    "Hey bro, are you coming to college tomorrow?",
    "Congratulations! You have won a free iPhone. Claim your prize now!",
    "Your OTP for the transaction is 483921. Do not share it.",
    "URGENT! You have won ₹50,000. Click now to claim your reward!",
    "Can you send me the notes from today's class?"
]

for message in test_messages: #"Take every message from this list, one at a time, and run it through the model."

    message_tfidf = vectorizer.transform([message])

    prediction = model.predict(message_tfidf)

    probability = model.predict_proba(message_tfidf)

    spam_probab = probability[0][1] * 100

    print("\nMessage:", message)
    print("Prediction:", prediction[0])
    print(f"Spam Probability: {spam_probab:.2f}%")