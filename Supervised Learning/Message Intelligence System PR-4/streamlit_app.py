
import streamlit as st
import pandas as pd
from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB

st.set_page_config(page_title="Message Intelligence System", page_icon="🛡️")
st.title("🛡️ Message Intelligence System")
st.write("Predict whether a message is Legitimate (0) or Spam (1) from its numerical features.")

DATA = Path("Message_Intelligence_Dataset_5200.xlsx")
FEATURES = ["message_length","word_count","num_urls","num_digits","num_special_chars",
            "spam_keyword_score","legit_keyword_score","sender_activity_score",
            "sender_account_age_days","messages_sent_last_24h","hour_of_day","day_of_week"]

@st.cache_resource
def train_models():
    if not DATA.exists():
        raise FileNotFoundError("Put Message_Intelligence_Dataset_5200.xlsx beside streamlit_app.py.")
    data = pd.read_excel(DATA)
    X, y = data[FEATURES], data["spam_label"].astype(int)
    models = {
        "KNN": Pipeline([("imputer",SimpleImputer(strategy="median")),("scale",StandardScaler()),("model",KNeighborsClassifier(n_neighbors=7))]),
        "SVM RBF": Pipeline([("imputer",SimpleImputer(strategy="median")),("scale",StandardScaler()),("model",SVC(kernel="rbf",probability=True,random_state=42))]),
        "Gaussian Naive Bayes": Pipeline([("imputer",SimpleImputer(strategy="median")),("scale",StandardScaler()),("model",GaussianNB())])
    }
    for model in models.values():
        model.fit(X,y)
    return models

try:
    models = train_models()
except Exception as exc:
    st.error(str(exc))
    st.stop()

choice = st.selectbox("Select classifier",list(models))
defaults = {"message_length":75,"word_count":11,"num_urls":0,"num_digits":0,
"num_special_chars":0,"spam_keyword_score":0,"legit_keyword_score":1,
"sender_activity_score":55.0,"sender_account_age_days":297.0,
"messages_sent_last_24h":8.0,"hour_of_day":12,"day_of_week":3}
values = {}
with st.form("features"):
    st.subheader("Message and sender features")
    cols = st.columns(2)
    for i, feature in enumerate(FEATURES):
        with cols[i%2]:
            if feature in ["sender_activity_score","sender_account_age_days","messages_sent_last_24h"]:
                values[feature] = st.number_input(feature.replace("_"," ").title(),min_value=0.0,value=float(defaults[feature]))
            elif feature == "hour_of_day":
                values[feature] = st.number_input("Hour (0–23)",0,23,int(defaults[feature]))
            elif feature == "day_of_week":
                values[feature] = st.number_input("Day (0=Monday, 6=Sunday)",0,6,int(defaults[feature]))
            else:
                values[feature] = st.number_input(feature.replace("_"," ").title(),min_value=0,value=int(defaults[feature]))
    submitted = st.form_submit_button("Classify")
if submitted:
    row = pd.DataFrame([values],columns=FEATURES)
    model = models[choice]
    label = int(model.predict(row)[0])
    spam_prob = float(model.predict_proba(row)[0][list(model.classes_).index(1)])
    if label == 1:
        st.error("Prediction: SPAM MESSAGE")
    else:
        st.success("Prediction: LEGITIMATE MESSAGE")
    st.metric("Estimated spam probability",f"{spam_prob:.1%}")
    st.caption("Educational demo trained on the supplied dataset. Validate and monitor before production use.")
