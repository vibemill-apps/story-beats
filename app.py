import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev")

# In-memory storage
items = []
next_id = 1

@app.route("/")
def index():
    return render_template("index.html", items=items)

@app.route("/add", methods=["POST"])
def add_item():
    global next_id
    title = request.form.get("title", "").strip()
    if title:
        item = {
            "id": next_id,
            "title": title,
            "status": "pending",
            "emoji": request.form.get("emoji", "📝")
        }
        items.append(item)
        next_id += 1
    return redirect(url_for("index"))

@app.route("/toggle/<int:item_id>", methods=["POST"])
def toggle_item(item_id):
    for item in items:
        if item["id"] == item_id:
            if item["status"] == "pending":
                item["status"] = "done"
            else:
                item["status"] = "pending"
            break
    return redirect(url_for("index"))

@app.route("/delete/<int:item_id>", methods=["POST"])
def delete_item(item_id):
    global items
    items = [item for item in items if item["id"] != item_id]
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
# tweak
