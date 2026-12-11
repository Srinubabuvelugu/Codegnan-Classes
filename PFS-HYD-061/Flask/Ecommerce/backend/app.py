from flask import Flask, request, jsonify, session

from database import createTables, AuthenticationQueries

from utils import generateHashPassword, verifyHashPassword
from functools import wraps



app = Flask(__name__)
app.secret_key = "sdhlfvbvn;maeioufhvpmoaij hrpgfyvbpwiaoihrvjk"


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
    return jsonify({'status':'success',
                    "msg": "Logined successfully"})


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

if __name__ == '__main__':
    print(createTables())
    app.run(debug=True)