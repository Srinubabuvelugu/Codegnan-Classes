from flask import Flask, redirect, request, url_for, session, jsonify

from flask_cors import CORS

app = Flask(__name__)

CORS(app, resources={
    r"/students*": {"origins": "http://localhost:5173"}
})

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


# register a student
@app.route('/students', methods = ['POST'])
def register_student():
    student_data = request.get_json()
    if 'name' not in student_data:
        return jsonify({'status':'error', 'msg':"Name is require to register student"}), 400
    if 'age' not in student_data:
        return jsonify({'status':'error', 'msg':"Age is require to register student"}), 400
    if 'class' not in student_data:
        return jsonify({'status':'error', 'msg':"Class is require to register student"}), 400
    id = len(data) + 1
    data[id] = student_data
    return jsonify({'status':'success', 
                    'msg':f"Student registerd successfully and id is {id}"}), 201


# register a student
@app.route('/students/<int:id>', methods = ['PUT'])
def update_student(id):
    #check id exists or not
    if id not in data:
        return jsonify({'status':'error', 'msg':'Student id not found'}), 404
    #check data format
    student_data = request.get_json()
    if 'name' not in student_data:
        return jsonify({'status':'error', 'msg':"Name is require to register student"}), 400
    if 'age' not in student_data:
        return jsonify({'status':'error', 'msg':"Age is require to register student"}), 400
    if 'class' not in student_data:
        return jsonify({'status':'error', 'msg':"Class is require to register student"}), 400

    # update student data
    data[id] = student_data
    
    return jsonify({'status':'success', 
                    'msg':"Student data successfully"}), 200


# Partial update
@app.route('/students/<int:id>', methods = ['PATCH'])
def partial_update_student(id):
    #check id exists or not
    if id not in data:
        return jsonify({'status':'error', 'msg':'Student id not found'}), 404

    student_data = request.get_json()
    data[id]['name'] = student_data.get('name') or data[id]['name'] 
    data[id]['age'] = student_data.get('age') or data[id]['age'] 
    data[id]['class'] = student_data.get('class') or data[id]['class'] 
    return jsonify({'status':'success', 'msg':f"student id: {id} data updated"})






# main
if __name__ == "__main__":
    app.run(debug=True)