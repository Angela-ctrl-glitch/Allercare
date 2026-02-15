# ---------- IMPORTS ----------
import joblib
from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

# ---------- LOAD ML MODEL ----------
model = joblib.load("food_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# ---------- FLASK APP ----------
app = Flask(__name__)
CORS(app)

# ---------- MySQL CONNECTION ----------
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",  # 🔴 Change if needed
        database="allercare"
    )

# ---------- REGISTER ----------
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    email = data.get('email')
    password = generate_password_hash(data.get('password'))

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (email, password) VALUES (%s, %s)",
            (email, password)
        )
        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"message": "Registration successful"}), 201

    except mysql.connector.errors.IntegrityError:
        return jsonify({"error": "Email already exists"}), 400

# ---------- LOGIN ----------
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user and check_password_hash(user[0], password):
        return jsonify({"message": "Login successful"}), 200
    else:
        return jsonify({"error": "Invalid email or password"}), 401

# ---------- FOOD PREDICTION ----------
@app.route('/predict_food', methods=['POST'])
def predict_food():
    data = request.json
    print("Received data:", data)  # DEBUG LINE

    ingredients = data.get("ingredients")

    transformed = vectorizer.transform([ingredients])
    prediction = model.predict(transformed)

    print("Prediction:", prediction[0])  # DEBUG LINE

    return jsonify({"result": prediction[0]}), 200


# ---------- RUN SERVER ----------
if __name__ == '__main__':
    app.run(debug=True)
