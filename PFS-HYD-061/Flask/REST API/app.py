from flask import Flask, redirect, request, url_for, session, jsonify

app = Flask(__name__)


data = {
    1:{'name':"srinu", "age":12, "class":6},
    2:{'name':"babu", "age":11, "class":6},
    3:{'name':"mahi", "age":11, "class":5},
    4:{'name':"siri", "age":12, "class":6},
    5:{'name':"siva", "age":8, "class":3},
    6:{'name':"ram", "age":9, "class":4}
        
}

@app.route('/')
def home():
    return jsonify({"status":"success", 
                    "msg":"This is student management application"})

@app.route('/students')
def get_students():
    return jsonify(data)

# return student data based on id
@app.route('/students/<int:id>')
def get_students_by_id(id):
    if id in data:
        return jsonify({"status":"Success", "Student data":data[id]})
    return jsonify({'status':'error', 'msg':"Student id not found"}), 404



# main
if __name__ == "__main__":
    app.run(debug=True)