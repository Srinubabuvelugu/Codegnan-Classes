from flask import Flask, request, jsonify, session
from flask_cors import CORS
from database import createTables, AuthenticationQueries, AdminQueries, UserQueries

from utils import generateHashPassword, verifyHashPassword
from functools import wraps
import os
import uuid
from werkzeug.utils import secure_filename

app = Flask(__name__)


app.secret_key = "sdhlfvbvn;maeioufhvpmoaij hrpgfyvbpwiaoihrvjk"
CORS(
    app,
    resources={
        r"/*": {
            "origins": [
                "http://localhost:5173",
                "http://127.0.0.1:5173"
            ]
        }
    },
    supports_credentials=True
)

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = False


# create images folder if not exist
if not os.path.exists('images'):
    os.mkdir('images')
if not os.path.exists('images/products'):
    os.mkdir('images/products')

if not os.path.exists('images/profiles'):
    os.mkdir('images/profiles')

# login required decorator
def login_required(fun):
    @wraps(fun)
    def wrapper(*args, **kwargs):
        if 'id' not in session:
            return jsonify({'status':'error',
                            'msg':"Please login"}), 401
        return fun(*args, **kwargs)
    return wrapper

# admin_required decorator
def admin_required(fun):
    @wraps(fun)
    @login_required
    def wrapper(*args, **kwargs):
        if 'role' not in session or 'admin' != session['role']:
            return jsonify({'status':'error',
                            'msg':"Access is required"}), 403
        return fun(*args, **kwargs)
    return wrapper




@app.route('/')
def home():
    return "Ecommerce API is running"



@app.route('/register', methods = ['POST'])
def register():
    user_data = request.get_json()
    fields = ['username', 'email', 'phone', 'password', 'confirm_password']
    for field in fields:
        if field not in user_data:
            return jsonify({'status':'error',
                            'msg':f"{field} is required"}),400

    # check password and confirm_password both same or not
    if user_data['password'] != user_data['confirm_password']:
        return jsonify({'status':'error',
                        'msg':'Password missmatch'}), 400
    # check email alredy exists or not
    data = AuthenticationQueries.getUserData(email=user_data['email'])
    if data:
        return jsonify({"status":'error', 'msg':'Email Already exists'}), 409
    
    # store user data in database
    msg = AuthenticationQueries.createAccount(name= user_data['username'],
                                              email=user_data['email'],
                                              phone=user_data['phone'],
                                              password=generateHashPassword(user_data['password']))
    return jsonify({'ststus':'success',
                    'msg':msg}), 201
    

# login api
@app.route('/login', methods=['POST'])
def login():
    login_data = request.get_json()
    fields = ['email', 'password']
    for field in fields:
        if field not in login_data:
            return jsonify({'status':'error',
                            'msg':f"{field} is required"}),400
    
    # check email exists or not
    data = AuthenticationQueries.getUserData(email=login_data['email'])
    if not data:
        return jsonify({"status":"error",
                        "msg":"Email not exists"}), 400
    # verify password
    status = verifyHashPassword(password=login_data['password'],
                                hash_password=data['hashpassword'])
    if not status:
        return jsonify({"status":"error",
                    "msg":"Password miss match"}), 400

    # store the user data in session
    session.clear()

    session['id'] = data['userid']
    session['username'] = data['username']
    session['role'] = data['role']

    return jsonify({
        'status': 'success',
        'msg': 'Login successful',
        'role': data['role'],
        'username': data['username']
    }), 200

# ###############################################################
#                               Admin routes
# ###############################################################
# admin dashboard api
@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    data = {'Total_product':150,
            'Total_users':100,
            'Total_orders':56,
            'Total_amount':102535}
    return jsonify({'status':'success',
                    "data":data}), 200
## Admin products api
# Products api
@app.route('/admin/products')
@admin_required
def admin_products():
    # get filtering parameter
    # get all product info from database
    products_data = AdminQueries.getProducts()
    return jsonify({'status':'success',
                    'data':products_data}), 200

# add new product api
@app.route('/admin/products/add-product', methods =['POST'])
@admin_required
def admin_add_product():
    productname = request.form.get('productname')
    category = request.form.get('category')
    description = request.form.get('description')
    stock = request.form.get('stock')
    price = request.form.get('price')
    image = request.files.get('image')
    
    fields = [productname, category, description, stock, price, image]
    for field in fields:
        if not field:
            return jsonify({'status':'error',
                            'msg':f"{field} is required"}),400

    # create unique image name
    img_name = image.filename
    file_type = img_name.split('.')[-1]
    if file_type not in {'png', 'jpeg', 'jpg','webp'}:
        return jsonify({'status':'error',
                        'msg':'File type not allowed'}), 400
    
    unique_name = str(uuid.uuid1()) +"_"+ secure_filename(img_name)
    # store image locally
    filepath = os.path.join('images','products', unique_name)
    image.save(filepath)

    data = (productname, category,description, stock,
                             price, unique_name, filepath)
    msg = AdminQueries.addProduct(product_data=data)

    return jsonify({'status':'success',
                    'msg':msg}), 201



# get product info by product id
@app.route('/admin/products/<int:product_id>')
@admin_required
def admin_product_view(product_id):
    data = AdminQueries.getProducts(product_id=product_id)
    if not data:
        return jsonify({'status':'error',
                        'msg':"Product id not found"}), 404
    return jsonify({'status':'success',
                    'data':data}), 200

# update product data api
@app.route('/admin/products/<int:product_id>/update', methods=['PATCH'])
@admin_required
def admin_update_product(product_id:int):
    # get product info 
    data = AdminQueries.getProducts(product_id=product_id)

    productname = request.form.get('productname', data['productname'])
    category = request.form.get('category', data['category'])
    description = request.form.get('description', data['description'])
    stock = request.form.get('stock', data['stock'])
    price = request.form.get('price', data['price'])
    image = request.files.get('image')
    

    # create unique image name
    unique_name = data['filename']
    filepath = data['filepath']
    if image:
        img_name = image.filename
        file_type = img_name.split('.')[-1]
        if file_type not in {'png', 'jpeg', 'jpg','webp'}:
            return jsonify({'status':'error',
                            'msg':'File type not allowed'}), 400
        
        unique_name = str(uuid.uuid1()) +"_"+ secure_filename(img_name)
        # store image locally
        filepath = os.path.join('images','products', unique_name)
        image.save(filepath)
        # remove the old image
        os.remove(data['filepath'])

    data = (productname, category,description, stock,
                             price, unique_name, filepath, product_id)
    msg = AdminQueries.updateProduct(product_data=data)

    return jsonify({'status':'success',
                    'msg':msg}), 200




# ======================================================================
#                           User Router
# ======================================================================

# User side products
@app.route('/products')
def products():
    # filtering

    products = AdminQueries.getProducts()
    return jsonify({'status':'success', 'data':products}),200

# view product
@app.route('/products/<int:product_id>')
def view_product(product_id):
    product = AdminQueries.getProducts(product_id=product_id)
    return jsonify({'status':'success', 
                    'data':product}), 200

# add to cart
@app.route('/products/<int:product_id>/add-to-cart', methods=['POST'])
@login_required
def add_to_cart(product_id):
    data = request.get_json()
    
    userid = session['id']
    quantity = data.get('quantity',1)
    msg = UserQueries.addToCart(productid=product_id, 
                                userid=userid,
                                quantity=quantity)
    return jsonify({'status':'success', 
                    'msg':msg})

# view cart
@app.route('/cart')
@login_required
def cart():
    # get current user cart items
    cart_items = UserQueries.cart(userid=session['id'])
    total = sum(item['subtotal'] for item in cart_items)
    return jsonify({'status':'success',
                    'data':cart_items,
                    "total":total}), 200







if __name__ == '__main__':
    print(createTables())
    app.run(debug=True)