import pandas as pd
from pandas.core.arrays.datetimelike import dtype_to_unit
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report
import joblib
import os

df_uci = pd.read_csv(
    "../data/SMSspamCollection",
    sep="\t",
    names=["label", "message"]
)

df_synthetic = pd.read_csv(
    "../data/synthetic_sms_spam_ham_100000.txt",
    sep="\t",
    names=["label", "message"],
    comment="#"
)

indian_messages = []

indian_dataset_path = "../data/IIITD_spam.txt"

if os.path.exists(indian_dataset_path):

    print("\nIIITD dataset found.")

    with open(
        indian_dataset_path,
        "r",
        encoding="utf-8",
        errors="replace"
    ) as file:

        for line in file:

            line = line.strip()

            if line:
                indian_messages.append(line)

else:

    print("\nIIITD dataset not found.")
    print("Skipping optional external Indian SMS dataset.")


df_indian = pd.DataFrame({
    "label": ["spam"] * len(indian_messages),
    "message": indian_messages
})

df = pd.concat(
    [df_uci, df_indian],
    ignore_index=True
)

print("\n--- DATASET SIZES BEFORE MERGING ---")
print("UCI dataset:", df_uci.shape)
print("Synthetic dataset:", df_synthetic.shape)
print("Indian dataset:", df_indian.shape)

print("\n--- LABEL DISTRIBUTION ---")
print("\nUCI:")
print(df_uci["label"].value_counts())

print("\nSynthetic:")
print(df_synthetic["label"].value_counts())

print("\nIndian:")
print(df_indian["label"].value_counts())

df["message"] = df["message"].astype(str).str.strip()
df["label"] = df["label"].astype(str).str.strip().str.lower()

df = df[df["message"] != ""]

print("\n--- DUPLICATE ANALYSIS ---")

print("UCI unique messages:", df_uci["message"].nunique())
print("UCI duplicates:", df_uci["message"].duplicated().sum())

print("Synthetic unique messages:", df_synthetic["message"].nunique())
print("Synthetic duplicates:", df_synthetic["message"].duplicated().sum())

print("Indian unique messages:", df_indian["message"].nunique())
print("Indian duplicates:", df_indian["message"].duplicated().sum())

print("\nTotal rows before duplicate removal:", len(df))
print("Total unique messages:", df["message"].nunique())
df = df.drop_duplicates(subset=["message"])

print("\n--- SYNTHETIC DATA QUALITY CHECK ---")

print("Synthetic empty messages:",
      (df_synthetic["message"].astype(str).str.strip() == "").sum())

print("Synthetic non-empty messages:",
      (df_synthetic["message"].astype(str).str.strip() != "").sum())

print("Synthetic unique non-empty messages:",
      df_synthetic.loc[
          df_synthetic["message"].astype(str).str.strip() != "",
          "message"
      ].nunique())

print("\n--- MOST COMMON SYNTHETIC MESSAGES ---")
print(df_synthetic["message"].value_counts().head(10))


print("\nCombined dataset:")
print(df.shape)

print("\nClass distribution:")
print(df["label"].value_counts())

print("\nFirst 10 messages:")
print(df.head(10))



print(df.head())
print(df.shape)
print(df.columns)
print(df["label"].value_counts())

X = df["message"]
Y = df["label"]
print(X.head())
print(Y.head())

X_train, X_test, Y_train, Y_test = train_test_split(X, Y,

    test_size = 0.2, random_state = 42,stratify= Y)


print("Training data:", len(X_train))
print("Testing data:", len(X_test))

vectorizer = TfidfVectorizer(analyzer="char",ngram_range=(3, 5))

X_train_tfidf = vectorizer.fit_transform(X_train) #The vectorizer learns from the training data: what words exist how frequently in appears across message
X_test_tfidf = vectorizer.transform(X_test) #Because we don't want the test data influencing what the vectorizer learned.
print("\n--- TF-IDF INFORMATION ---")

print("Training TF-IDF shape:", X_train_tfidf.shape)
print("Testing TF-IDF shape:", X_test_tfidf.shape)

print("Number of features:", len(vectorizer.get_feature_names_out()))
model = LogisticRegression(
    class_weight="balanced",
    C=2
)
#model = LogisticRegression(class_weight="balanced")
model.fit(X_train_tfidf,Y_train)
Y_pred = model.predict(X_test_tfidf)
accuracy = accuracy_score(Y_test, Y_pred)
cm = confusion_matrix(Y_test, Y_pred)
print("Confusion Matrix:", cm)
print(Y_pred[:20])


print("classified report:\n",classification_report(Y_test, Y_pred))
print("Accuracy:", accuracy * 100, "%")
joblib.dump(model,"../spam_model.pkl")
joblib.dump(vectorizer, "../tfidf_vectorizer.pkl")

print("Training TF-IDF shape:", X_train_tfidf.shape)
print("Testing TF-IDF shape:",X_test_tfidf.shape)
print(vectorizer.get_feature_names_out()[:20])
print(X_train.iloc[0])


print("\n--- MISSED SPAM MESSAGES ---")

missed_spam = (Y_test == "spam") & (Y_pred == "ham")

print("Number of missed spam:", missed_spam.sum())

for message in X_test[missed_spam]:
    print("-", message)


print("\n--- FINAL DATASET CHECK ---")

print("Total messages:", len(df))
print("Duplicate messages:", df["message"].duplicated().sum())
print("Empty messages:", (df["message"].str.strip() == "").sum())

print("\nFinal class distribution:")
print(df["label"].value_counts())

#FINAL MODEL TRAINING ON ALL DATA

final_vectorizer = TfidfVectorizer(
    analyzer="char",
    ngram_range=(3, 5)
)

X_all_tfidf = final_vectorizer.fit_transform(X)

final_model = LogisticRegression(
    class_weight="balanced",
    C=2
)

final_model.fit(X_all_tfidf, Y)

joblib.dump(final_model, "../spam_model.pkl")
joblib.dump(final_vectorizer, "../tfidf_vectorizer.pkl")

print("\n--- FINAL MODEL SAVED ---")
print("Training messages:", len(X))
print("TF-IDF shape:", X_all_tfidf.shape)
print("Model saved successfully.")
print("Vectorizer saved successfully.")
