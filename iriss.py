
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split   # <- correct sub‑module
from sklearn.ensemble import RandomForestClassifier
import joblib

# 1️⃣ Load the data
iris = load_iris()
X, y = iris.data, iris.target     # clearer names

# 2️⃣ Split into train / test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, stratify=y, random_state=42
)

# 3️⃣ Train the model
clf = RandomForestClassifier(random_state=42)
clf.fit(X_train, y_train)         # <- .fit (not .fir)

# (optional) quick accuracy check
print("Test accuracy:", clf.score(X_test, y_test))

# 4️⃣ Save the trained model
joblib.dump(clf, r"D:/Info project/Info.pkl")  # use raw‑string or double backslashes
