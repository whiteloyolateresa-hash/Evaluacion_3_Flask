from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def inicio():
    return render_template("index.html")


def calcular_promedio(nota1, nota2, nota3):
    return (nota1 + nota2 + nota3) / 3


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    promedio = None
    estado = None
    error = None

    if request.method == "POST":
        try:
            nota1 = float(request.form.get("nota1", ""))
            nota2 = float(request.form.get("nota2", ""))
            nota3 = float(request.form.get("nota3", ""))
            asistencia = float(request.form.get("asistencia", ""))

            notas_validas = all(
                10 <= nota <= 70 for nota in [nota1, nota2, nota3]
            )

            if not notas_validas or not 0 <= asistencia <= 100:
                error = (
                    "Las notas deben estar entre 10 y 70 "
                    "y la asistencia entre 0 y 100."
                )
            else:
                promedio = calcular_promedio(nota1, nota2, nota3)

                if promedio >= 40 and asistencia >= 75:
                    estado = "Aprobado"
                else:
                    estado = "Reprobado"

        except ValueError:
            error = "Completa todos los campos con números válidos."

    return render_template(
        "ejercicio1.html",
        promedio=promedio,
        estado=estado,
        error=error
    )

def obtener_nombre_mayor(nombres):
    return max(nombres, key=len)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    nombre_mayor = None
    cantidad = None
    error = None

    if request.method == "POST":
        nombres = [
            request.form.get("nombre1", "").strip(),
            request.form.get("nombre2", "").strip(),
            request.form.get("nombre3", "").strip()
        ]

        if not all(nombres):
            error = "Debes ingresar los tres nombres."
        elif len({nombre.casefold() for nombre in nombres}) < 3:
            error = "Los tres nombres deben ser diferentes."
        else:
            nombre_mayor = obtener_nombre_mayor(nombres)
            cantidad = len(nombre_mayor)

    return render_template(
        "ejercicio2.html",
        nombre_mayor=nombre_mayor,
        cantidad=cantidad,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)