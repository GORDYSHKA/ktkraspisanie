from app.web import app
from app import db
db.init()
app.run(host="0.0.0.0",port=8080)
