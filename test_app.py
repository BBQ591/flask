from flask import Flask, request, abort

app = Flask(__name__)

items = [
    {"id": 1, "name": "Keyboard", "price": 75.00},
    {"id": 2, "name": "Mouse", "price": 40.00},
]


@app.get("/app/items")
def get_items():
    return items, 200
