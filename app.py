from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///Travels.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Travels(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self) -> str:
        return f"{self.sno} - {self.title}"


with app.app_context():
    db.create_all()


@app.route("/", methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        title = request.form.get('title')
        desc = request.form.get('desc')

        travel = Travels(title=title, desc=desc)
        db.session.add(travel)
        db.session.commit()

        return redirect('/?added=1')   # FIXED

    allTravels = Travels.query.all()
    return render_template('index.html', allTravels=allTravels)


@app.route("/show")
def show():
    allTravels = Travels.query.all()
    print(allTravels)
    return "<p>This is my new product</p>"


@app.route("/delete/<int:sno>")
def delete(sno):
    travel = Travels.query.filter_by(sno=sno).first()
    
    if travel:
        db.session.delete(travel)
        db.session.commit()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, port=8000)
