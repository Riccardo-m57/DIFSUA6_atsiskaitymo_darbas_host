from flask import Flask, render_template, request, redirect, url_for
from config import Config
from models import db, Kontaktas, Pastaba

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

# db paleidimo, lentelių sukūrimo kodas
with app.app_context():
    db.create_all()


###############################
# CRUD app
###############################

###############################
# R - read
###############################

@app.route("/")
def show_all_rows():
    """
    List view - kontaktų sąrašo rodinys
    """
    search_text = request.args.get("paieska")
    if search_text:
        all_rows = Kontaktas.query.filter(
            Kontaktas.vardas.ilike("%" + search_text + "%")
        ).all()
    else:
        all_rows = Kontaktas.query.all()
    return render_template("index.html", all_rows=all_rows)


@app.route("/kontaktai/<int:kontakto_id>", methods=["POST", "GET"])
def show_one_contact(kontakto_id):
    """
    Detail view - vieno kontakto rodinys
    + galimybė pridėti pastabą kontaktui
    """
    one_contact_row = Kontaktas.query.get(kontakto_id)
    if not one_contact_row:
        return f"Blogas id, kontaktas id {kontakto_id} neegzistuoja"

    if request.method == "POST":
        tekstas = request.form.get("tekstas")
        tipas = request.form.get("tipas")

        if tekstas and tipas:
            pastaba = Pastaba(tekstas=tekstas, tipas=tipas)
            pastaba.kontaktas = one_contact_row
            db.session.add(pastaba)
            db.session.commit()

    return render_template("one_contact.html", one_contact_row=one_contact_row)


###############################
# C - create
###############################

@app.route("/new", methods=["POST", "GET"])
def create_new_contact():
    if request.method == "GET":
        return render_template("new_contact.html")

    vardas = request.form.get("vardas")
    telefonas = request.form.get("telefonas")
    el_pastas = request.form.get("el_pastas")

    if vardas and telefonas:
        new_contact = Kontaktas(vardas=vardas, telefonas=telefonas, el_pastas=el_pastas)
        db.session.add(new_contact)
        db.session.commit()

    return redirect(url_for("show_all_rows"))


###############################
# D - delete
###############################

@app.route("/kontaktai/delete/<int:kontakto_id>", methods=["POST"])
def delete_contact(kontakto_id):
    one_contact_row = Kontaktas.query.get(kontakto_id)
    if one_contact_row:
        db.session.delete(one_contact_row)
        db.session.commit()
    return redirect(url_for("show_all_rows"))


###############################
# U - update
###############################

@app.route("/kontaktai/update/<int:kontakto_id>", methods=["GET", "POST"])
def update_contact(kontakto_id):
    one_contact_row = Kontaktas.query.get(kontakto_id)
    if not one_contact_row:
        return f"Blogas id, kontaktas id {kontakto_id} neegzistuoja"

    if request.method == "GET":
        return render_template("edit_contact.html", one_contact_row=one_contact_row)

    vardas = request.form.get("vardas")
    telefonas = request.form.get("telefonas")
    el_pastas = request.form.get("el_pastas")

    if vardas and telefonas:
        one_contact_row.vardas = vardas
        one_contact_row.telefonas = telefonas
        one_contact_row.el_pastas = el_pastas
        db.session.commit()

    return redirect(url_for("show_all_rows"))


if __name__ == "__main__":
    app.run(port=5005)