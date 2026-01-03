import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from feature_extraction import extract_features

data = pd.read_csv('../dataset/phishing.csv')

X = data['url'].apply(lambda x: extract_features(x))
y = data['label']
X = list(X)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=200, random_state=42)

model.fit(X_train, y_train)

predictions = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, predictions))

test_url = "http://free-login-bank.com/verify"
result = model.predict([extract_features(test_url)])
print("Prediction:", "Phishing" if result[0] == 1 else "Legitimate")
