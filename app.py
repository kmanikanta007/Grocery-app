from flask import Flask, jsonify
import os

app = Flask(__name__)

# Grocery products
products = [
    {"id": 1, "name": "Rice", "price": 60},
    {"id": 2, "name": "Milk", "price": 30},
    {"id": 3, "name": "Sugar", "price": 45},
    {"id": 4, "name": "Tomatoes", "price": 40},
    {"id": 5, "name": "Potatoes", "price": 35}
]

cart = []
orders = []
payments = []
# Home page
@app.route("/")
def home():
    return """
    
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Online Grocery Delivery</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Arial, sans-serif;
        }

        body {
            min-height: 100vh;
            background: linear-gradient(135deg, #e8f5e9, #f1f8e9);
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .container {
            width: 100%;
            max-width: 850px;
            background: white;
            padding: 50px 35px;
            border-radius: 18px;
            text-align: center;
            box-shadow: 0 10px 35px rgba(0, 0, 0, 0.1);
        }

        h1 {
            color: #218838;
            font-size: 36px;
            margin-bottom: 15px;
            letter-spacing: 1px;
        }

        h2 {
            color: #333;
            font-size: 25px;
            margin-bottom: 12px;
        }

        p {
            color: #777;
            font-size: 16px;
            margin-bottom: 35px;
        }

        .links {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 20px;
        }

        .links a {
            display: block;
            text-decoration: none;
            background: #28a745;
            color: white;
            padding: 18px;
            border-radius: 10px;
            font-size: 17px;
            font-weight: 600;
            transition: 0.3s ease;
        }

        .links a:hover {
            background: #19692c;
            transform: translateY(-4px);
            box-shadow: 0 6px 15px rgba(40, 167, 69, 0.25);
        }

       
        @media (max-width: 600px) {
            .container {
                padding: 35px 20px;
            }

            h1 {
                font-size: 27px;
            }

            h2 {
                font-size: 21px;
            }

            .links {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>

<body>

    <div class="container">

        <h1>🥦 ONLINE GROCERY DELIVERY</h1>

        <h2>Welcome to Grocery Store</h2>

        <p>Python Flask Cloud Application</p>

        <div class="links">
            <a href="/products">🛒 View Products</a>

            <a href="/cart">🧺 View Cart / Add Rice</a>
            
            <a href="/payment">💳 Payment</a>
           
            <a href="/orders">📦 Place Order</a>
        </div>

      </div>

</body>
</html>

    """

# View products
@app.route("/products")
def view_products():
    return jsonify(products)

# Add Rice to cart
@app.route("/cart")
def add_cart():
    cart.append(products[0])
    return jsonify({
        "message": "Rice added to cart",
        "cart": cart
    })

@app.route("/payment")
def add_payment():
    payments.append(products[0])
    return jsonify({
        "message": " pay for the items",
        "payment": payments
    })

# Place order
@app.route("/orders")
def place_order():
    if not cart:
        return jsonify({"message": "Cart is empty"})

    total = sum(item["price"] for item in cart)

    order = {
        "order_id": len(orders) + 1,
        "total": total,
        "status": "Order Confirmed"
    }

    orders.append(order)
    cart.clear()

    return jsonify(order)

# Run application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
