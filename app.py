
from flask import Flask,render_template,url_for,redirect,request
app = Flask(__name__)

# ATM MEMORY STORAGE (Dictionary)
# Format → account_number : {"name":..., "balance":...}
accounts = {}

@app.route("/")
def home():
    return render_template("register.html")

# CREATE ACCOUNT
@app.route("/create", methods=["POST"])
def create_account():
    acc_no = request.form["acc_no"]
    name = request.form["name"]
    balance = int(request.form["balance"])

    accounts[acc_no] = {"name": name, "balance": balance}
    return redirect(url_for("dashboard", acc_no=acc_no))

# DASHBOARD
@app.route("/dashboard/<acc_no>")
def dashboard(acc_no):
    data = accounts[acc_no]
    return render_template("dashboard.html", acc_no=acc_no, data=data)

# DEPOSIT
@app.route("/deposit/<acc_no>", methods=["POST"])
def deposit(acc_no):
    amount = int(request.form["amount"])
    accounts[acc_no]["balance"] += amount
    return redirect(url_for("dashboard", acc_no=acc_no))

# WITHDRAW
@app.route('/withdraw/<acc_no>', methods=['POST'])
def withdraw(acc_no):
    amount = int(request.form['amount'])

    if accounts[acc_no]['balance'] >= amount:
        accounts[acc_no]['balance'] -= amount
        return redirect(url_for("dashboard", acc_no=acc_no))
    else:
        return f'''
        Requested amount is greater than current balance <br>
        <a href="/dashboard/{acc_no}">Go Back to Dashboard</a>
        '''
# DELETE ACCOUNT
@app.route("/delete/<acc_no>")
def delete(acc_no):
    accounts.pop(acc_no)
    return redirect(url_for("home"))
if __name__ == "__main__":
    app.run(debug=True)



