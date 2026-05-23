from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import date

app = Flask(__name__)

# DATABASE CONFIG

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///reminders.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# DATABASE MODEL

class Reminder(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    date = db.Column(db.String(100), nullable=False)

    time = db.Column(db.String(100), nullable=False)

# HOME PAGE

@app.route('/')
def home():

    reminders = Reminder.query.all()

    today_date = str(date.today())

    today_reminders = []

    upcoming_reminders = []

    for reminder in reminders:

        if reminder.date == today_date:

            today_reminders.append(reminder)

        else:

            upcoming_reminders.append(reminder)

    return render_template(
        'index.html',
        today_reminders=today_reminders,
        upcoming_reminders=upcoming_reminders
    )

# ADD REMINDER

@app.route('/add', methods=['POST'])
def add():

    title = request.form['title']

    reminder_date = request.form['date']

    reminder_time = request.form['time']

    new_reminder = Reminder(
        title=title,
        date=reminder_date,
        time=reminder_time
    )

    db.session.add(new_reminder)

    db.session.commit()

    return redirect('/')

# DELETE REMINDER

@app.route('/delete/<int:id>')
def delete(id):

    reminder = Reminder.query.get(id)

    db.session.delete(reminder)

    db.session.commit()

    return redirect('/')

# RUN APP
if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)

app = app