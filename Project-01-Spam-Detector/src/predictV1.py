import tkinter as tk
import joblib

model = joblib.load("../spam_model.pkl")
vectorizer = joblib.load("../tfidf_vectorizer.pkl")

def classify_message(message):
    message_tfidf = vectorizer.transform([message])

    prediction = model.predict(message_tfidf)

    probability = model.predict_proba(message_tfidf)

    spam_probab = probability[0][1] * 100
    return prediction[0], spam_probab

def check_message():
    message = message_box.get("1.0", tk.END).strip()

    if message == "":
        print("Please enter a message.")
        return

    prediction, spam_probab = classify_message(message)

    if prediction == "spam":
        result_label.config(
            text=f"SPAM MESSAGE\nSpam Probability: {spam_probab:.2f}%"
        )
    else:
        result_label.config(
            text=f"LEGITIMATE MESSAGE\nSpam Probability: {spam_probab:.2f}%"
        )

root = tk.Tk() #creates the main application window.

root.title("SMS Spam Detector")
root.geometry("600x400")

label =  tk.Label(root, text = "Enter your Message: ")
label.pack(pady=20) #tells Tkinter Put this widget inside the window.

message_box = tk.Text(root, height = 8, width = 60)

message_box.pack()

result_label = tk.Label(root, text = "Result: ")
result_label.pack(pady=10)



check_button = tk.Button(root, text = "Check Message", command = check_message)
check_button.pack(pady=20)



root.mainloop()






