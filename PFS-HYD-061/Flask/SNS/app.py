from flask import Flask, render_template, request, redirect, session, url_for, flash, send_file


from database import createTables, AuthenticationQuaries, NotesQueries, FilesQueries
from utils import sendEmail, generateOTP, generateHashPassword, verifyHashPassword

from werkzeug.utils import secure_filename
import uuid
import os
from mimetypes import guess_type


# flask instance
app = Flask(__name__)
app.secret_key = "aieflbjkadfbhvlenh iulrnhgw; oeurhgq;iorhgj 4l5iu4"



# check weather the 'upload' folder is exists or not 
# if not exists create 'upload' folder
if not os.path.exists('upload'):
    os.mkdir('upload')




# ======================================================================
#                              Authentication Routes
# ======================================================================
@app.route('/')
def home():
    return render_template('home.html')


# login route
@app.route('/login', methods =['GET','POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = AuthenticationQuaries.getUserData(email=email)
        hash_password = user.get('hashpassword')
        if not hash_password:
            print("Email Not Exists")
            return redirect('/login')
        status = verifyHashPassword(password=password, hash_password=hash_password)
        if status == False:
            print("Incorrect Password")
            return redirect('/login')
        # strore user data in session
        session.clear()
        session['id'] = user['userid']
        session['email'] =email
        session['username'] = user['username']
        return redirect('/dashboard')




# register route
@app.route('/register', methods =['GET','POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        print(username, email, password, confirm_password)

        # check password and confirm_password both are same or not
        if password != confirm_password:
            print("Password missmatch")
            return redirect('/register')

        # check user email already exists in database or not
        user = AuthenticationQuaries.getUserData(email= email)
        if isinstance(user, dict) and user.get('userid'):
            print("Email Already Exists")
            return redirect('/register')

        # generate otp 
        otp = generateOTP()
        # send otp via email
        content = f"""Hi {username},

Welcome to SNM!  
To complete your registration, please use the One-Time Password (OTP) below:

🔑 OTP: {otp}

This code will expire in **10 minutes** for security purposes.

If you did not request this code, please ignore this email.

Thank you for joining us,  
The SNM Team"""

        status, msg = sendEmail(to_email=email,
                                subject="OTP Verification for SNM Register!!!",
                                body =content )
        if status == False:
            print(msg)
            return redirect('/register')
        # store user data in session
        session.clear()
        session['otp'] = otp
        session['email'] = email
        session['password'] = password
        session['username'] = username
        # redirect to verify otp
        return redirect('/verifyotp')


@app.route('/verifyotp', methods=['GET','POST'])
def verify_otp():
    if 'otp' not in session:
        return redirect('/register')
    if request.method == 'GET':
        return render_template('verifyotp.html')
    if request.method == 'POST':
        otp = request.form.get('otp', type=int)
        # if otp is incorrect
        if otp != session['otp']:
            print("Incorrect OTP")
            return redirect('/verifyotp')
        # otp correct and store user data in database
        hash_password = generateHashPassword(password=session['password'])
        msg = AuthenticationQuaries.createUserAccount(name=session['username'],
                                                      email=session['email'],
                                                      password=hash_password)
        print(msg)
        return redirect('/login')




@app.route('/dashboard')
def dashboard():
    if 'id' not in session:
        return redirect('/login')
    if request.method == 'GET':
        return render_template('dashboard.html')

@app.route('/dashboard/notes')
def mynotes():
    if 'id' not in session:
        return redirect('/login')
    # get user note from databse
    search_title = request.args.get('search')
    all_notes = NotesQueries.getNotesByUserId(userid=session.get('id'), title = search_title)
    return render_template('/notes.html', notes = all_notes or {})

@app.route('/dashboard/notes/add-notes', methods = ['GET','POST'])
def addnotes():
    if 'id' not in session:
        return redirect('/login')
    if request.method == 'GET':
        return render_template('addnotes.html')
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        msg = NotesQueries.addNotes(userid=session['id'], title=title, content=content)
        flash(msg)
        return redirect(url_for('mynotes'))

# view notes
@app.route('/dashboard/notes/view/<int:notesid>')

def view_notes(notesid):
    if 'id' not in session:
        return redirect('/login')
    notes = NotesQueries.getNotesByNotesId(userid=session['id'], notesid=notesid)
    title = notes.get('title')
    content = notes.get('content')
    return render_template('viewnotes.html', title=title, content=content)
    

# Update notes
@app.route('/dashboard/notes/update/<int:notesid>', methods = ['GET','POST'])
def update_notes(notesid):
    if 'id' not in session:
        return redirect('/login')
    if request.method == 'GET':
        notes = NotesQueries.getNotesByNotesId(userid=session['id'], notesid=notesid)
        title = notes.get('title')
        content = notes.get('content')
        return render_template('updatenotes.html', 
                               title=title, 
                               content=content, 
                               notesid= notesid)
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        # update notes content with notes id
        msg = NotesQueries.updateNotes(userid=session['id'], 
                                       notesid=notesid,
                                       title=title,
                                       content=content)
        flash(msg)
        return redirect(url_for('mynotes'))


        


# delete notes
@app.route('/dashboard/notes/delete/<int:notesid>')
def delete_notes(notesid):
    if 'id' not in session:
        return redirect('/login')
    msg= NotesQueries.deleteNotes(userid=session['id'], notesid=notesid)
    flash(msg)
    return redirect(url_for('mynotes'))

# =====================================================================================
#                                   Files Routes
# =====================================================================================
#my file route
@app.route('/dashboard/files')
def myfiles():
    if 'id' not in session:
        return redirect('/login')
    # get all files metadata from database
    search_file_name = request.args.get('search')
    all_files = FilesQueries.getFilesByUserId(userid=session['id'])
    return render_template('files.html', files = all_files or {})




# upload new file
@app.route('/dashboard/files/upload-file>', methods = ['GET', 'POST'])
def uploadfile():
    if 'id' not in session:
        return redirect('/login')
    if request.method == 'GET':
        return render_template('uploadfile.html')
    if request.method == 'POST':
        file = request.files.get('file')
        # find the file metadata
        original_name = file.filename
        file_ext = original_name.rsplit('.', 1)[-1]
        # check file_extantion in allowed extanctions
        if file_ext not in {'pdf','jpg', 'docx', 'png', 'ppt','csv', 'py'}:
            flash("File extantion not allowed")
            return redirect(url_for('uploadfile'))
        # seccure_filename 
        filename_secure = secure_filename(original_name)
        unique_name = str(uuid.uuid1()) +"_" + filename_secure
        file_path = os.path.join('upload', unique_name)
        # save file
        file.save(file_path)
        # get file size
        file_size = os.path.getsize(file_path)
        # file mime_type
        mime_type = guess_type(file_path)[0]
        # print(original_name, file_ext, filename_secure, unique_name, file_path, mime_type)
        userid = session['id']
        data = (userid, original_name, unique_name, mime_type, file_path, file_size)
        msg = FilesQueries.uploadFile(file_data=data)
        flash(msg)
        return redirect(url_for('myfiles'))
        


# File operations
# view file 
@app.route("/dashboard/files/view/<int:fileid>")
def view_file(fileid):
    if 'id' not in session:
        return redirect('/login')
    file_data = FilesQueries.getFilesByFileId(userid=session['id'], fileid=fileid)
    if not file_data:
        flash("File id not found")
    path = file_data['filepath']
    mime_type = file_data['mimetype']
    return send_file(path_or_file=path, 
                     mimetype= mime_type, 
                     as_attachment=False)

# Download file
@app.route("/dashboard/files/download/<int:fileid>")
def download_file(fileid):
    if 'id' not in session:
        return redirect('/login')
    file_data = FilesQueries.getFilesByFileId(userid=session['id'], fileid=fileid)
    if not file_data:
        flash("File id not found")
    path = file_data['filepath']
    mime_type = file_data['mimetype']
    return send_file(path_or_file=path, 
                     mimetype= mime_type,
                     download_name=file_data['filename'],
                     as_attachment=True)

# Delete file 
@app.route('/dashboard/files/delete/<int:fileid>')
def delete_file(fileid):
    if 'id' not in session:
        return redirect('/login')

    file_data = FilesQueries.getFilesByFileId(userid=session['id'], fileid=fileid)
    os.remove(file_data['filepath']) # delte file from upload folder
    msg = FilesQueries.deleteFile(userid=session['id'], fileid=fileid)
    
    
    flash(msg)
    return redirect(url_for('myfiles'))










@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')






# main
if __name__ == "__main__":
    print(createTables())
    app.run(debug=True, port = 5001)
