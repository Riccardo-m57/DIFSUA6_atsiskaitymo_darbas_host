from flask_sqlalchemy import SQLAlchemy
import datetime

# db objektas
db = SQLAlchemy()


class Kontaktas(db.Model):  # type: ignore
    __tablename__ = "kontaktai"

    id = db.Column(db.Integer, primary_key=True)
    vardas = db.Column(db.String, nullable=False)
    telefonas = db.Column(db.String, nullable=False)
    el_pastas = db.Column(db.String, nullable=True)
    ivedimo_data = db.Column(db.DateTime, default=datetime.datetime.now)

    pastabos = db.relationship(
        "Pastaba",
        backref="kontaktas",
        cascade="all, delete-orphan"
    )

    @property
    def pilnas_kontaktas(self):
        """
        Grąžina suformatuotą kontakto informaciją vienoje eilutėje.
        """
        email = self.el_pastas if self.el_pastas else "-"
        return f"{self.vardas} | {self.telefonas} | {email}"

    @property
    def turi_el_pasta(self):
        """
        Grąžina True jei kontaktas turi el. paštą, kitu atveju False.
        """
        return bool(self.el_pastas)

    def __str__(self):
        return f"{self.id} {self.vardas} {self.telefonas} {self.el_pastas} {self.ivedimo_data}"


class Pastaba(db.Model):
    __tablename__ = "pastabos"

    id = db.Column(db.Integer, primary_key=True)
    tekstas = db.Column(db.String, nullable=False)
    tipas = db.Column(db.String, nullable=False)  # pvz. "Skambutis", "Email", "Pastaba"
    kontaktas_id = db.Column(db.Integer, db.ForeignKey("kontaktai.id"), nullable=False)

    def __str__(self):
        return f"{self.id} {self.tekstas} {self.tipas}"