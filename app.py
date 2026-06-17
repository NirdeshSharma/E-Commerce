from flask import Flask, render_template

app = Flask(__name__)

products = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 50000,
        "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500"
    },
    {
        "id": 2,
        "name": "Smartphone",
        "price": 25000,
        "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500"
    },
    {
        "id": 3,
        "name": "Headphones",
        "price": 2000,
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500"
    }
]

@app.route('/')
def home():
    return render_template('index.html', products=products)

if __name__ == '__main__':
    app.run(debug=True)