# vamos a prepara programa para uin Rentacar

from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DATABASE = "database.db"

def get_db_connetion():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    conn = get_db_connetion()
    autos = conn.execute("SELECT * FROM autos ORDER BY id ASC").fetchall()
    conn.close()
    return render_template("index.html", autos = autos)

#================== Create =======================================
@app.route("/crear", methods=["GET", "POST"])
def crear():
    if request.method == "POST":
        marca = request.form["marca"]
        modelo = request.form["modelo"]
        anio = request.form["anio"]
        placa = request.form["placa"]
        precio_dia = request.form["precio_dia"]
        disponible = request.form["disponible"]

        conn = get_db_connetion()
        conn.execute("""
             INSERT INTO autos (marca, modelo, anio, placa, precio_dia, disponible)
             VALUES (?,?,?,?,?,?) """,
            (marca, modelo, anio, placa, precio_dia, disponible))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    return render_template("crear.html")

# ====================== EDITAR ======================================================
@app.route("/editar/<int:id>", methods =["GET", "POST"])
def editar(id):
    conn = get_db_connetion()
    auto = conn.execute("SELECT * FROM autos WHERE id = ?", (id,)).fetchone()

    if auto is None:
        conn.close()
        return "Carro no se encontro"
    
    if request.method == "POST":
        marca = request.form["marca"]
        modelo = request.form["modelo"]
        anio = request.form["anio"]
        placa = request.form["placa"]
        precio_dia = request.form["precio_dia"]
        disponible = request.form["disponible"]

        conn.execute("""
                UPDATE autos
                SET marca = ?, modelo = ?, anio = ?, placa = ?, precio_dia = ?, disponible = ?
                 WHERE id = ? """,
                  (marca, modelo, anio, placa, precio_dia, disponible, id))
        
        conn.commit()
        conn.close()

        return redirect(url_for("index"))
    conn.close()
    return render_template("editar.html", auto = auto)

#====================== Eliminar ===========================
@app.route("/eliminar/<int:id>")
def eliminar(id):
    conn = get_db_connetion()
    conn.execute("DELETE FROM autos WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

#=============== Programam Principal ===========================
if __name__ == "__main__":
    app.run(debug = True)








