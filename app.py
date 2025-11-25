from flask import Flask, request, redirect, url_for, render_template, make_response

app = Flask(__name__)

userdata = {}
personal = {}
professional = {}


@app.route('/')
def home():
    return render_template("index.html")



@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('uname')
        password = request.form.get('upassword')
        email = request.form.get('uemail')

        if username in userdata:
            return f"{username} already exists"

        userdata[username] = {'password': password, 'email': email}
        personal[username] = []
        professional[username] = []

        return redirect(url_for('dashboard'))

    return render_template('register.html')



@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('uname')
        password = request.form.get('upassword')

        if username not in userdata:
            return "Username not found"
        if userdata[username]['password'] != password:
            return "Incorrect password"

       
        resp = make_response(redirect(url_for('dashboard')))
        resp.set_cookie('userdata', username)
        return resp

    return render_template('login.html')



@app.route('/dashboard')
def dashboard():
    username = request.cookies.get('userdata')
    if username and username in userdata:
        return render_template('dashboard.html', username=username)
    return redirect(url_for('login'))



@app.route('/personal_event', methods=['GET', 'POST'])
def personal_event():
    username = request.cookies.get('userdata')
    if not username or username not in userdata:
        return redirect(url_for('login'))

   
    if request.method == "POST" and "pename" in request.form:
        name = request.form.get('pename')
        date = request.form.get('pedate')
        relation = request.form.get('perename')
        personal[username].append({'Event_Name': name, 'Event_Date': date, 'relation': relation})
        return redirect(url_for('view_personal'))

    return render_template('add_personal_form.html')


@app.route('/view_personal', methods=['GET', 'POST'])
def view_personal():
    username = request.cookies.get('userdata')
    if not username or username not in userdata:
        return redirect(url_for('login'))

    # DELETE
    if request.method == "POST" and "delete" in request.form:
        index = request.form.get("delete")
        if index is not None:
            personal[username].pop(int(index))
        return redirect(url_for('view_personal'))

    # EDIT
    if request.method == "POST" and "update_event" not in request.form and "delete" not in request.form:
        index = request.form.get("index")
        if index is not None:
            return render_template('view_personal.html', view_events=personal[username], edit_index=int(index))

    # UPDATE
    if request.method == "POST" and "update_event" in request.form:
        index = int(request.form.get("index"))
        personal[username][index]['Event_Name'] = request.form.get("pename")
        personal[username][index]['Event_Date'] = request.form.get("pedate")
        personal[username][index]['relation'] = request.form.get("perename")
        return redirect(url_for('view_personal'))

    return render_template('view_personal.html', view_events=personal[username])




@app.route('/professional_event', methods=['GET', 'POST'])
def professional_event():
    username = request.cookies.get('userdata')
    if not username or username not in userdata:
        return redirect(url_for('login'))

    
    if request.method == "POST" and "ename" in request.form:
        Name = request.form.get('ename')
        Date = request.form.get('edate')
        Company = request.form.get('eoname')
        Email = request.form.get('eemail')
        professional[username].append({
            'Event Name': Name,
            'Event Date': Date,
            'Organization Name': Company,
            'Orgnaization Mail': Email
        })
        return redirect(url_for('view_professional'))

    return render_template('add_professional.html')



@app.route('/view_professional', methods=['GET', 'POST'])
def view_professional():
    username = request.cookies.get('userdata')
    if not username or username not in userdata:
        return redirect(url_for('login'))

    # DELETE
    if request.method == "POST" and "delete" in request.form:
        index = request.form.get("delete")
        if index is not None:
            professional[username].pop(int(index))
        return redirect(url_for('view_professional'))

    # EDIT
    if request.method == "POST" and "update_event" not in request.form and "delete" not in request.form:
        index = request.form.get("index")
        if index is not None:
            return render_template('view_professional.html', view_events=professional[username], edit_index=int(index))

    # UPDATE
    if request.method == "POST" and "update_event" in request.form:
        index = int(request.form.get("index"))
        professional[username][index] = {
            'Event Name': request.form.get("ename"),
            'Event Date': request.form.get("edate"),
            'Organization Name': request.form.get("eoname"),
            'Orgnaization Mail': request.form.get("eemail")
        }
        return redirect(url_for('view_professional'))

    return render_template('view_professional.html', view_events=professional[username])


@app.route('/delete_account/<username>')
def delete_account(username):
    if username in userdata:
        userdata.pop(username)
        personal.pop(username, None)
        professional.pop(username, None)
    resp = make_response(redirect(url_for('register')))
    resp.delete_cookie('userdata')
    return resp



@app.route('/logout')
def logout():
    resp = make_response(redirect(url_for('login')))
    resp.delete_cookie('userdata')
    return resp



app.run(debug=True, use_reloader=True)
