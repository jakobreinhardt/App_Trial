from flask import Flask, request, redirect, url_for, render_template_string
from sqlalchemy import create_engine, Column, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import uuid
from datetime import datetime
import os

app = Flask(__name__)

# Database setup
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, 'meals.db')
engine = create_engine(f'sqlite:///{db_path}')
Base = declarative_base()
Session = sessionmaker(bind=engine)

class Meal(Base):
    __tablename__ = 'meals'
    id = Column(String, primary_key=True)
    meal = Column(String)
    timestamp = Column(DateTime)

Base.metadata.create_all(engine)

form_html = """
<html>
  <head><title>Daily Meal Entry</title></head>
  <body>
    <h1>Enter your daily meal</h1>
    <form method="post" action="/submit">
      <input type="text" name="meal" placeholder="What did you eat today?" required>
      <button type="submit">Submit</button>
    </form>
    <a href="/meals">Show all meals</a>
  </body>
</html>
"""

@app.route("/", methods=["GET"])
def index():
    return render_template_string(form_html)

@app.route("/submit", methods=["POST"])
def submit():
    meal_text = request.form.get("meal")
    if not meal_text:
        return "Meal is required.", 400
    meal_id = str(uuid.uuid4())
    now = datetime.now()
    session = Session()
    meal_entry = Meal(id=meal_id, meal=meal_text, timestamp=now)
    session.add(meal_entry)
    session.commit()
    session.close()
    return f"<h2>Meal saved!</h2><p>Meal: {meal_text}</p><p>ID: {meal_id}</p><a href='/'>Back</a>"

@app.route("/meals", methods=["GET"])
def show_meals():
    session = Session()
    meals = session.query(Meal).order_by(Meal.timestamp.desc()).all()
    session.close()
    meal_list = "<ul>" + "".join([f"<li>{m.timestamp.strftime('%Y-%m-%d %H:%M:%S')}: {m.meal} (ID: {m.id})</li>" for m in meals]) + "</ul>"
    return f"<h2>All Meals</h2>{meal_list}<a href='/'>Back</a>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)