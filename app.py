import os, sqlite3
from datetime import datetime
from flask import Flask, render_template, request, jsonify, redirect, url_for
from pathlib import Path

BASE = Path(__file__).resolve().parent
DB = BASE / "tasks.db"
app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-for-production")

SEED = [
 ("Dashboard Development","Create dashboard (with new UI)","09-08-23",0,"Development","Not started yet"),
 ("Video for homepage","Video tutorial for starting page","08-08-23",0,"Development","Not started yet"),
 ("Design Concept (3 screens)","Dashboard, Profile, Reports - create design concepts","07-08-23",15,"UI/UX","In Progress"),
 ("Report #555","App Report","05-08-23",15,"","In Progress"),
 ("Loader","Animation for loader","04-09-23",100,"Motion Design","Complete"),
 ("Logo","Logo + 4 Illustrations","04-10-23",100,"","Complete"),
 ("Form Development","Create new payment form","Temporary delay",0,"Development","Delay"),
 ("Welcome Video","Create new welcome video","Temporary delay",0,"","Delay"),
]
def connect():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
def init_db():
    with connect() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, description TEXT,
        deadline TEXT, progress INTEGER DEFAULT 0, category TEXT, status TEXT,
        assignee TEXT DEFAULT 'Team member')""")
        if c.execute("SELECT COUNT(*) FROM tasks").fetchone()[0] == 0:
            c.executemany("INSERT INTO tasks(title,description,deadline,progress,category,status) VALUES(?,?,?,?,?,?)", SEED)
init_db()

@app.route("/")
def home():
    with connect() as c: tasks=[dict(x) for x in c.execute("SELECT * FROM tasks ORDER BY id")]
    return render_template("index.html", tasks=tasks)

@app.route("/api/health")
def health():
    return jsonify(status="healthy", application="Task Manager", timestamp=datetime.utcnow().isoformat()+"Z")

@app.route("/api/tasks", methods=["GET","POST"])
def tasks_api():
    if request.method == "GET":
        with connect() as c: return jsonify([dict(x) for x in c.execute("SELECT * FROM tasks ORDER BY id")])
    d=request.get_json(force=True)
    with connect() as c:
        cur=c.execute("INSERT INTO tasks(title,description,deadline,progress,category,status,assignee) VALUES(?,?,?,?,?,?,?)",
          (d.get("title","New task"),d.get("description",""),d.get("deadline",""),int(d.get("progress",0)),d.get("category",""),d.get("status","Not started yet"),d.get("assignee","Team member")))
        return jsonify(id=cur.lastrowid),201

@app.route("/api/tasks/<int:task_id>", methods=["PATCH","DELETE"])
def task_api(task_id):
    with connect() as c:
        if request.method=="DELETE":
            c.execute("DELETE FROM tasks WHERE id=?",(task_id,)); return jsonify(ok=True)
        d=request.get_json(force=True)
        allowed={"title","description","deadline","progress","category","status","assignee"}
        fields={k:v for k,v in d.items() if k in allowed}
        if not fields: return jsonify(ok=False),400
        sql=", ".join(f"{k}=?" for k in fields)
        c.execute(f"UPDATE tasks SET {sql} WHERE id=?",(*fields.values(),task_id))
        return jsonify(ok=True)
if __name__=="__main__":
    app.run(host="0.0.0.0",port=int(os.environ.get("PORT",5000)),debug=False)
