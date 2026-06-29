from flask import Flask, request, render_template
import pickle
import re

app = Flask(__name__)

CATEGORY_EMOJIS = {
    "Account": "👤",
    "Billing": "💳",
    "Cancellation": "❌",
    "Complaint": "⚠️",
    "Delivery": "🚚",
    "General Help": "🛟",
    "General Inquiry": "❓",
    "Greeting": "👋",
    "Product Inquiry": "📦",
    "Refund/Return": "💰",
    "Technical": "🛠️",
}

# Load model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# SAME preprocessing function
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'@\w+', '', text)
    text = re.sub(r'[^a-zA-Z ]', '', text)
    return text

@app.route('/')
def home():
    return render_template("home.html")

@app.route('/ticket')
def ticket():
    return render_template("ticket.html")

@app.route('/predict', methods=['POST'])
def predict():
    user_input = request.form['ticket']

    # Preprocess input
    cleaned = clean_text(user_input)

    # Convert to TF-IDF
    vector_input = vectorizer.transform([cleaned])

    # Predict
    prediction = model.predict(vector_input)[0]

    return render_template("output.html", result=prediction, emoji=CATEGORY_EMOJIS.get(prediction, "🎫"))

if __name__ == "__main__":
    app.run(debug=True)
