from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        task = request.form["task"]
        tasks.append({"name": task, "done": False})
        return redirect("/")

    return render_template("index.html", tasks=tasks)


@app.route("/complete/<int:id>")
def complete(id):
    tasks[id]["done"] = True
    return redirect("/")


@app.route("/delete/<int:id>")
def delete(id):
    tasks.pop(id)
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)