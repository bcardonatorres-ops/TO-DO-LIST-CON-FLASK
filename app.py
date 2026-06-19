# Importamos Flask para crear la aplicacion web
from flask import Flask, render_template, request, redirect, url_for


# Creamos la aplicacion Flask
app = Flask(__name__)



# Lista donde se almacenaran los usuarios registrados
# Se utiliza una lista para evitar usar base de datos
usuarios = []


# Lista con tareas iniciales del sistema
tareas = [

    {
        "nombre": "Curso de Flask",
        "estado": "Pendiente"
    },

    {
        "nombre": "Curso de Python",
        "estado": "Pendiente"
    },

    {
        "nombre": "Curso HTML y CSS",
        "estado": "Completado"
    }

]



# -----------------------------------------
# Pagina inicial
# -----------------------------------------

@app.route("/")
def inicio():

    return render_template("inicio.html")



# -----------------------------------------
# Inicio de sesion
# -----------------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():


    mensaje = ""


    if request.method == "POST":


        usuario = request.form["usuario"]

        password = request.form["password"]



        # Recorremos la lista de usuarios registrados
        for user in usuarios:


            if user["usuario"] == usuario and user["password"] == password:


                return redirect(url_for("mostrar_tareas"))



        mensaje = "Usuario o contraseña incorrectos"



    return render_template(
        "login.html",
        mensaje=mensaje
    )



# -----------------------------------------
# Registro de usuario
# -----------------------------------------

@app.route("/registro", methods=["GET", "POST"])
def registro():


    if request.method == "POST":


        usuario = request.form["usuario"]

        password = request.form["password"]



        nuevo_usuario = {

            "usuario": usuario,

            "password": password

        }


        usuarios.append(nuevo_usuario)


        return redirect(url_for("login"))



    return render_template("registro.html")



# -----------------------------------------
# Mostrar lista de tareas
# -----------------------------------------

@app.route("/tareas")
def mostrar_tareas():


    return render_template(
        "tareas.html",
        tareas=tareas
    )



# -----------------------------------------
# Agregar nueva tarea
# -----------------------------------------

@app.route("/agregar", methods=["POST"])
def agregar():


    nueva_tarea = request.form["tarea"]



    tareas.append(

        {
            "nombre": nueva_tarea,

            "estado": "Pendiente"
        }

    )



    return redirect(url_for("mostrar_tareas"))



# -----------------------------------------
# Eliminar tarea
# -----------------------------------------

@app.route("/eliminar/<int:posicion>")
def eliminar(posicion):


    tareas.pop(posicion)


    return redirect(url_for("mostrar_tareas"))



# -----------------------------------------
# Ejecutar aplicacion
# -----------------------------------------
# -----------------------------------------
# Cambiar estado de tarea
# -----------------------------------------

@app.route("/editar/<int:posicion>")
def editar(posicion):


    if tareas[posicion]["estado"] == "Pendiente":


        tareas[posicion]["estado"] = "Completado"


    else:


        tareas[posicion]["estado"] = "Pendiente"



    return redirect(url_for("mostrar_tareas"))

if __name__ == "__main__":


    app.run(debug=True)