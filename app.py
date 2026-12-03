from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Lista en memoria para almacenar las tareas
tareas = [
    {"id": 1, "texto": "Aprender los fundamentos de Flask", "completada": True},
    {"id": 2, "texto": "Crear mi primera aplicación web en Python", "completada": False},
]
contador_id = 3


@app.route("/")
def inicio():
    return render_template("index.html", tareas=tareas)


@app.route("/agregar", methods=["POST"])
def agregar():
    global contador_id
    texto = request.form.get("tarea", "").strip()
    if texto:
        tareas.append({"id": contador_id, "texto": texto, "completada": False})
        contador_id += 1
    return redirect(url_for("inicio"))


@app.route("/completar/<int:tarea_id>")
def completar(tarea_id):
    for tarea in tareas:
        if tarea["id"] == tarea_id:
            tarea["completada"] = not tarea["completada"]
            break
    return redirect(url_for("inicio"))


@app.route("/eliminar/<int:tarea_id>")
def eliminar(tarea_id):
    global tareas
    tareas = [t for t in tareas if t["id"] != tarea_id]
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)