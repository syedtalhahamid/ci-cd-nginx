from flask import Flask, request, render_template

app = Flask(__name__)

cart = []

@app.route("/add/<item>")
def add_to_cart(item):
    cart.append(item)
    return f"Added {item} to cart. <a href='/view'>View Cart</a>"

@app.route("/view")
def view_cart():
    return render_template("cart.html", cart=cart)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5016)
