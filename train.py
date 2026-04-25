from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib


data = load_iris()
X = data.data
y = data.target


X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.3, random_state=42
)


X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.5, random_state=42
)


model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)


val_pred = model.predict(X_val)
val_acc = accuracy_score(y_val, val_pred)

print(f"Validation accuracy: {val_acc:.3f}")


test_pred = model.predict(X_test)
test_acc = accuracy_score(y_test, test_pred)

print(f"Test accuracy: {test_acc:.3f}")


joblib.dump(model, "model.joblib")

print("Model saved as model.joblib")