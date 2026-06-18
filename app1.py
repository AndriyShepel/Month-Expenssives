from flask import Flask, render_template, request, redirect, url_for, flash, session
from datetime import date
from functions_db import *
from database import init_db
from werkzeug.security import generate_password_hash, check_password_hash
import os
import string
import random
from send_message import send_email, from_email, password
import time


app = Flask(__name__)
init_db()
app.secret_key = ("#%Pyt-hon&*")
user_date = date.today()

def generate_password():
    characters = string.ascii_letters + string.digits
    password = "".join(random.choice(characters) for result in range(8))
    return password

def is_logged():
    return 'company_name' in session

def current_company():
    name_company = session.get('company_name')
    if not name_company:
        return None
    return get_company_by_name(name_company)

@app.route("/", methods=["POST", "GET"])
def main():    
    if not is_logged():
        flash("Спочатку зареєструйтесь на сайті!")
        return redirect(url_for('login'))

    company = current_company()
    if not company:
        return redirect(url_for('login'))

    if request.method == "POST":
        name = request.form.get("name")
        price = float(request.form.get("price"))
        category = request.form.get("category")
        
        
        create_expenssive(company_id=company.id, name=name, price=price, category=category, date=user_date, day=int(user_date.strftime("%d")))
        flash("Витрату додано!")

        return redirect(url_for('main'))

    all_categories = get_all_categories(company.id)

    choise_category = request.args.get("filter", "all")

    if choise_category == 'all':
        filter_expenssives = get_all_expenssives(company.id)

    else:
        filter_expenssives = get_expenssive_from_category(company.id, choise_category)

    return render_template('main.html', expenssive=filter_expenssives,
                                        categories=all_categories,
                                        choise_category=choise_category)

@app.route('/total', methods=["POST", "GET"])
def total_prices():

    if not is_logged():
        flash("Спочатку зареєструйтесь на сайті!")
        return redirect(url_for('login'))
    
    company = current_company()
    
    week_1 = prices_of_first_week(company.id)
    week_2 = prices_of_second_week(company.id)
    week_3 = prices_of_third_week(company.id)
    week_4 = prices_of_fourth_week(company.id)
    last_days = prices_of_last_days(company.id)
    return render_template("month_total.html",
                           week_1=week_1,
                           week_2=week_2,
                           week_3=week_3,
                           week_4=week_4,
                           last_days=last_days)

@app.route("/delete/<name>")
def delete(name):
    expenssive = get_expenssive_by_name(name)
    delete_expenssive(expenssive.id)
    flash(f"Витрату {name} успішно видаленно!")
    return redirect(url_for('main'))

@app.route("/login", methods=["GET", "POST"])
def login():
    email = request.args.get("email")
    if request.method == 'POST':
        name_company = request.form.get('login')
        password = request.form.get('password')

        company = get_company_by_name(name_company)
        if not company:
            flash(f'Компанія {name_company} не існує!')
            return redirect(url_for("login"))
        
        if not check_password_hash(company.password, password):
            company.password = password
            flash("Пароль некоректний!")
            return redirect(url_for("login", email=name_company))
        

        session['company_name'] = company.name

        flash(f'Вітаємо, {company.name}!')
        return redirect(url_for("main"))

    return render_template('login.html', login=email)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == 'POST':
        name_company = request.form.get('register')
        password = request.form.get('password')

        if company_exists(name_company):
            flash('Така компанія вже є!')
            return redirect(url_for('register'))
        else:
        
            password_hash = generate_password_hash(password)

            flash(f'Компанія {name_company} зареєстрована!')
            add_company(name_company, password_hash)

        return redirect(url_for('login'))

    return render_template('register.html')

@app.route("/restore_password/<email>", methods=["GET", "POST"])
def restore_password(email):

    company = get_company_by_name(email)

    timer_seconds = 30

    if "restore_password" not in session:
        new_password = generate_password()
        session["restore_password"] = new_password
        session["restore_time"] = time.time()
        restore_user_password(name=email, user_password=generate_password_hash(new_password))
    
    new_password = session["restore_password"]

    if time.time() - session["restore_time"] > 30:
        session.pop("restore_password", None)
        session.pop("restore_time", None)
                
    if request.method == "POST":
        user_password = request.form.get("new_password")

        if not check_password_hash(company.password, user_password):
            flash(f"Некоректний пароль!")
                        
        else:
            flash(f"Введіть новий пароль")
            return redirect(url_for("login"))
           
    return render_template("restore_password.html", new_password=new_password,
                            timer_seconds=timer_seconds,
                            login_url=url_for("login"))

# if __name__ == "__main__":
#     port = int(os.environ.get("PORT", 5000))
#     app.run(host="0.0.0.0", port=port)
app.run(debug=True)