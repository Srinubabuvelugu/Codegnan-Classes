import os
import uuid
from decimal import Decimal, InvalidOperation
from functools import wraps

from dotenv import load_dotenv
from flask import Flask, request, jsonify, session, send_from_directory
from flask_cors import CORS
from werkzeug.exceptions import HTTPException
from werkzeug.utils import secure_filename

from database import createTables, AuthenticationQueries, AdminQueries, UserQueries
from utils import generateHashPassword, verifyHashPassword

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")
if not app.secret_key:
    raise RuntimeError("SECRET_KEY is missing. Copy .env.example to .env and set it.")

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = False  # set True behind HTTPS in production
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5 MB uploads

CORS(
    app,
    resources={r"/*": {"origins": ["http://localhost:5174", "http://127.0.0.1:5174"]}},
    supports_credentials=True,
)

ALLOWED_IMAGES = {"png", "jpeg", "jpg", "webp"}
PRODUCT_DIR = os.path.join("images", "products")
os.makedirs(PRODUCT_DIR, exist_ok=True)
os.makedirs(os.path.join("images", "profiles"), exist_ok=True)


# ---------- helpers ----------
def error(msg, code):
    return jsonify({"status": "error", "msg": msg}), code


def body():
    return request.get_json(silent=True) or {}


def login_required(fun):
    @wraps(fun)
    def wrapper(*args, **kwargs):
        if "id" not in session:
            return error("Please login", 401)
        return fun(*args, **kwargs)
    return wrapper


def admin_required(fun):
    @wraps(fun)
    @login_required
    def wrapper(*args, **kwargs):
        if session.get("role") != "admin":
            return error("Admin access required", 403)
        return fun(*args, **kwargs)
    return wrapper


def session_user():
    return {"id": session["id"], "username": session["username"], "role": session["role"]}


def save_image(image):
    """Validate + store an uploaded product image. Returns (filename, filepath)."""
    ext = image.filename.rsplit(".", 1)[-1].lower() if "." in image.filename else ""
    if ext not in ALLOWED_IMAGES:
        raise ValueError("File type not allowed. Use png, jpg, jpeg or webp")
    filename = f"{uuid.uuid4().hex}_{secure_filename(image.filename)}"
    image.save(os.path.join(PRODUCT_DIR, filename))
    return filename, f"images/products/{filename}"


def remove_file(path):
    if path and os.path.exists(path):
        os.remove(path)


def parse_product_fields(form, current=None):
    """Read product fields from a form. `current` supplies defaults for updates."""
    current = current or {}
    get = lambda k: (form.get(k) if form.get(k) is not None else current.get(k))
    name = (get("productname") or "").strip()
    category = (get("category") or "").strip()
    if not name:
        raise ValueError("productname is required")
    if not category:
        raise ValueError("category is required")
    try:
        price = Decimal(str(get("price")))
        stock = int(get("stock"))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError("price and stock must be numbers")
    if price < 0 or stock < 0:
        raise ValueError("price and stock cannot be negative")
    return name, category, (get("description") or "").strip(), stock, price


# ---------- error handlers ----------
@app.errorhandler(HTTPException)
def handle_http(e):
    return error(e.description, e.code)


@app.errorhandler(Exception)
def handle_unexpected(e):
    app.logger.exception(e)
    return error("Something went wrong on the server", 500)


# ---------- public + auth ----------
@app.route("/")
def home():
    return "Ecommerce API is running"


@app.route("/images/<path:filename>")
def images(filename):
    return send_from_directory("images", filename)


@app.route("/register", methods=["POST"])
def register():
    d = body()
    for field in ["username", "email", "phone", "password", "confirm_password"]:
        if not str(d.get(field, "")).strip():
            return error(f"{field} is required", 400)
    if len(d["password"]) < 8:
        return error("Password must be at least 8 characters", 400)
    if d["password"] != d["confirm_password"]:
        return error("Passwords do not match", 400)

    email = d["email"].strip().lower()
    if AuthenticationQueries.getUserData(email=email):
        return error("Email already exists", 409)

    msg = AuthenticationQueries.createAccount(
        name=d["username"].strip(),
        email=email,
        phone=d["phone"].strip(),
        password=generateHashPassword(d["password"]),
    )
    return jsonify({"status": "success", "msg": msg}), 201


@app.route("/login", methods=["POST"])
def login():
    d = body()
    for field in ["email", "password"]:
        if not str(d.get(field, "")).strip():
            return error(f"{field} is required", 400)

    user = AuthenticationQueries.getUserData(email=d["email"].strip().lower())
    # same message for both cases so emails can't be probed
    if not user or not verifyHashPassword(user["hashpassword"], d["password"]):
        return error("Incorrect email or password", 401)

    session.clear()
    session["id"] = user["userid"]
    session["username"] = user["username"]
    session["role"] = user["role"]
    return jsonify({"status": "success", "msg": "Login successful",
                    "user": session_user()}), 200


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"status": "success", "msg": "Logged out"}), 200


@app.route("/me")
def me():
    # 200 with user=null when logged out, so the frontend gets no console error
    user = session_user() if "id" in session else None
    return jsonify({"status": "success", "user": user}), 200


# ---------- admin ----------
@app.route("/admin/dashboard")
@admin_required
def admin_dashboard():
    return jsonify({"status": "success", "data": AdminQueries.dashboardStats()}), 200


@app.route("/admin/products")
@admin_required
def admin_products():
    return jsonify({"status": "success", "data": AdminQueries.getProducts()}), 200


@app.route("/admin/products/<int:product_id>")
@admin_required
def admin_product_view(product_id):
    data = AdminQueries.getProducts(product_id=product_id)
    if not data:
        return error("Product not found", 404)
    return jsonify({"status": "success", "data": data}), 200


@app.route("/admin/products/add-product", methods=["POST"])
@admin_required
def admin_add_product():
    image = request.files.get("image")
    if not image or not image.filename:
        return error("image is required", 400)
    try:
        name, category, description, stock, price = parse_product_fields(request.form)
        filename, filepath = save_image(image)
    except ValueError as e:
        return error(str(e), 400)

    msg = AdminQueries.addProduct((name, category, description, stock, price, filename, filepath))
    return jsonify({"status": "success", "msg": msg}), 201


@app.route("/admin/products/<int:product_id>/update", methods=["PATCH"])
@admin_required
def admin_update_product(product_id):
    current = AdminQueries.getProducts(product_id=product_id)
    if not current:
        return error("Product not found", 404)

    try:
        name, category, description, stock, price = parse_product_fields(request.form, current)
        filename, filepath = current["filename"], current["filepath"]
        image = request.files.get("image")
        if image and image.filename:
            new_name, new_path = save_image(image)
            remove_file(current["filepath"])
            filename, filepath = new_name, new_path
    except ValueError as e:
        return error(str(e), 400)

    msg = AdminQueries.updateProduct(
        (name, category, description, stock, price, filename, filepath, product_id))
    return jsonify({"status": "success", "msg": msg}), 200


# ---------- storefront ----------
@app.route("/products")
def products():
    return jsonify({"status": "success", "data": UserQueries.products()}), 200


@app.route("/products/<int:product_id>")
def view_product(product_id):
    product = UserQueries.products(product_id=product_id)
    if not product:
        return error("Product not found", 404)
    return jsonify({"status": "success", "data": product}), 200


@app.route("/products/<int:product_id>/add-to-cart", methods=["POST"])
@login_required
def add_to_cart(product_id):
    try:
        quantity = int(body().get("quantity", 1))
    except (TypeError, ValueError):
        return error("quantity must be a number", 400)
    if quantity < 1:
        return error("quantity must be at least 1", 400)
    if not UserQueries.products(product_id=product_id):
        return error("Product not found", 404)

    msg = UserQueries.addToCart(productid=product_id, userid=session["id"], quantity=quantity)
    return jsonify({"status": "success", "msg": msg}), 200


@app.route("/cart")
@login_required
def cart():
    items = UserQueries.cart(userid=session["id"])
    total = sum(item["subtotal"] for item in items)
    return jsonify({"status": "success", "data": items, "total": total}), 200


@app.route("/cart/<int:cartid>", methods=["PATCH"])
@login_required
def update_cart(cartid):
    try:
        quantity = int(body().get("quantity"))
    except (TypeError, ValueError):
        return error("quantity must be a number", 400)
    if quantity < 1:
        return error("quantity must be at least 1", 400)
    if not UserQueries.updateCartItem(cartid, session["id"], quantity):
        return error("Cart item not found", 404)
    return jsonify({"status": "success", "msg": "Cart updated"}), 200


@app.route("/cart/<int:cartid>", methods=["DELETE"])
@login_required
def remove_cart(cartid):
    if not UserQueries.removeCartItem(cartid, session["id"]):
        return error("Cart item not found", 404)
    return jsonify({"status": "success", "msg": "Item removed"}), 200


if __name__ == "__main__":
    print(createTables())
    app.run(debug=True)
