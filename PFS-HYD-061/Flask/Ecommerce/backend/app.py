from flask import Flask, request, jsonify

from database import createTables, AuthenticationQueries

from utils import generateHashPassword



app = Flask(__name__)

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
    


if __name__ == '__main__':
    print(createTables())
    app.run(debug=True)