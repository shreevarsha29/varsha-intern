from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345",
    database="customer"
)

cursor = db.cursor(dictionary=True)

@app.route('/customer', methods=['GET'])
def get_customer():
    cursor.execute("SELECT * FROM customer")
    customer = cursor.fetchall()
    return jsonify(customer)

@app.route('/customer/<int:cusid>', methods=['GET'])
def get_single_customer(cusid):

    cursor.execute("SELECT * FROM customer WHERE cus_id=%s", (cusid,))
    customer = cursor.fetchone()

    if customer:
        return jsonify(customer)

    return jsonify({"message": "Customer Not Found"}), 404


# -----------------------------
# POST - Add Customer
# -----------------------------
@app.route('/customer', methods=['POST'])
def add_customer():

    data = request.get_json()

    sql = """
    INSERT INTO customer(cus_name,email,phone)
    VALUES(%s,%s,%s)
    """

    values = (
        data["cusname"],
        data["email"],
        data["phone"]
    )

    cursor.execute(sql, values)
    db.commit()

    return jsonify({
        "message": "Customer Added Successfully"
    }), 201

@app.route('/customer/<int:cusid>', methods=['PUT'])
def update_customer(cusid):

    data = request.get_json()

    sql = """
    UPDATE customer
    SET
        cusname=%s,
        email=%s,
        phone=%s
    WHERE cusid=%s
    """

    values = (
        data["cusname"],
        data["email"],
        data["phone"],
        cusid
    )

    cursor.execute(sql, values)
    db.commit()

    return jsonify({
        "message": "Customer Updated Successfully"
    })

@app.route('/customer/<int:cusid>', methods=['DELETE'])
def delete_customer(cusid):

    cursor.execute(
        "DELETE FROM customer WHERE cusid=%s",
        (cusid,)
    )

    db.commit()

    return jsonify({
        "message": "Customer Deleted Successfully"
    })


if __name__ == '__main__':
    app.run(debug=True)