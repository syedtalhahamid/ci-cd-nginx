from flask import Flask, request, render_template

app = Flask(__name__)

products = []

@app.route("/add", methods=["GET", "POST"])
def add_product():
    if request.method == "POST":
        name = request.form["name"]
        price = request.form["price"]
        products.append({"name": name, "price": price})
        return "Product Added! <a href='/list'>See Products</a>"
    return render_template("add.html")

@app.route("/list")
def list_products():
    return render_template("list.html", products=products)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5013)
