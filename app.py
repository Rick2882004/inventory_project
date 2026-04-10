from flask import Flask, render_template, request, jsonify
from database import products

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


# ADD PRODUCT
@app.route("/add", methods=["POST"])
def add_product():
    data = request.json
    products.insert_one(data)
    return jsonify({"message": "Product Added"})


# VIEW PRODUCTS
@app.route("/view")
def view_products():
    data = list(products.find({}, {"_id":0}))
    return jsonify(data)


# DELETE PRODUCT
@app.route("/delete/<name>")
def delete_product(name):
    products.delete_one({"name": name})
    return jsonify({"message": "Product Deleted"})


# UPDATE PRODUCT
@app.route("/update", methods=["POST"])
def update_product():
    data = request.json
    products.update_one(
        {"name": data["name"]},
        {"$set": {"price": data["price"]}}
    )
    return jsonify({"message": "Updated"})




app.run(port=2100, debug=True)