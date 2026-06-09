from flask import Flask, render_template, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "your_secret_key"


# ----------------------------
# PRODUCTS DATABASE
# ----------------------------
products = [
    {
        "id": 1,
        "name": "Aatrey Buransh Classic Elixir",
        "price": 249,
        "image": "product1.jpg",
        "ml": "300 ml",
        "flavour": "Original Buransh",
        "description": "Natural Himalayan Buransh drink rich in antioxidants."
    },
    {
        "id": 2,
        "name": "Aatrey Buransh Sugar-Free Classic Elixir",
        "price": 279,
        "image": "product2.jpg",
        "ml": "300 ml",
        "flavour": "Original Buransh",
        "description": "Sugar-free healthy Buransh drink."
    },
    {
        "id": 3,
        "name": "Aatrey Buransh Premium Concentrate",
        "price": 549,
        "image": "product3.jpg",
        "ml": "750 ml",
        "flavour": "Original Buransh",
        "description": "Premium concentrate for mixing drinks."
    },
    {
        "id": 4,
        "name": "Aatrey Buransh Sugar-Free Concentrate",
        "price": 599,
        "image": "product4.jpg",
        "ml": "750 ml",
        "flavour": "Original Buransh",
        "description": "Healthy sugar-free concentrate."
    }
]


# ----------------------------
# CART COUNT (GLOBAL)
# ----------------------------
@app.context_processor
def cart_counter():
    cart = session.get("cart", {})
    count = sum(cart.values()) if isinstance(cart, dict) else 0
    return dict(cart_count=count)


# ----------------------------
# HOME PAGE
# ----------------------------
@app.route("/")
def home():
    return render_template("index.html", products=products)


# ----------------------------
# SHOP PAGE (same products)
# ----------------------------
@app.route("/shop")
def shop():
    return render_template("index.html", products=products)


# ----------------------------
# ELIXIR PAGE (same products)
# ----------------------------
@app.route("/elixir")
def elixir():
    return render_template("index.html", products=products)


# ----------------------------
# PRODUCT PAGE
# ----------------------------
@app.route("/product/<int:product_id>")
def product_detail(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        return redirect(url_for("home"))
    return render_template("product.html", product=product)


# ----------------------------
# ADD TO CART
# ----------------------------
@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):
    if "cart" not in session:
        session["cart"] = {}

    cart = session["cart"]

    if str(product_id) in cart:
        cart[str(product_id)] += 1
    else:
        cart[str(product_id)] = 1

    session["cart"] = cart
    return redirect(url_for("view_cart"))


# ----------------------------
# CART PAGE
# ----------------------------
@app.route("/cart")
def view_cart():
    cart = session.get("cart", {})
    cart_items = []
    total = 0

    for pid, qty in cart.items():
        product = next((p for p in products if p["id"] == int(pid)), None)
        if product:
            item = product.copy()
            item["qty"] = qty
            item["subtotal"] = qty * product["price"]
            total += item["subtotal"]
            cart_items.append(item)

    return render_template("cart.html", cart_items=cart_items, total=total)


# ----------------------------
# REMOVE ITEM
# ----------------------------
@app.route("/remove/<int:product_id>")
def remove(product_id):
    cart = session.get("cart", {})
    cart.pop(str(product_id), None)
    session["cart"] = cart
    return redirect(url_for("view_cart"))


# ----------------------------
# INCREASE QUANTITY
# ----------------------------
@app.route("/increase/<int:product_id>")
def increase(product_id):
    cart = session.get("cart", {})
    if str(product_id) in cart:
        cart[str(product_id)] += 1
    session["cart"] = cart
    return redirect(url_for("view_cart"))


# ----------------------------
# DECREASE QUANTITY
# ----------------------------
@app.route("/decrease/<int:product_id>")
def decrease(product_id):
    cart = session.get("cart", {})
    if str(product_id) in cart:
        cart[str(product_id)] -= 1
        if cart[str(product_id)] <= 0:
            del cart[str(product_id)]
    session["cart"] = cart
    return redirect(url_for("view_cart"))


# ----------------------------
# CHECKOUT
# ----------------------------
@app.route("/checkout")
def checkout():
    cart = session.get("cart", {})
    cart_items = []
    total = 0

    for pid, qty in cart.items():
        product = next((p for p in products if p["id"] == int(pid)), None)
        if product:
            item = product.copy()
            item["qty"] = qty
            item["subtotal"] = qty * product["price"]
            total += item["subtotal"]
            cart_items.append(item)

    return render_template("checkout.html", cart_items=cart_items, total=total)


# ----------------------------
# PLACE ORDER
# ----------------------------
@app.route("/place_order", methods=["POST"])
def place_order():
    session.pop("cart", None)
    return render_template("order_success.html")


# ----------------------------
# RUN SERVER
# ----------------------------
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
    
