from app import app
from models import db, Kontaktas, Pastaba


KONTAKTAI = [
    {"vardas": "Jonas Jonaitis", "telefonas": "+37060000001", "el_pastas": "jonas@example.com"},
    {"vardas": "Ona Onaitė", "telefonas": "+37060000002", "el_pastas": "ona@example.com"},
    {"vardas": "Petras Petraitis", "telefonas": "+37060000003", "el_pastas": "petras@example.com"},
    {"vardas": "Ieva Ievaitė", "telefonas": "+37060000004", "el_pastas": "ieva@example.com"},
    {"vardas": "Mantas Mantaitis", "telefonas": "+37060000005", "el_pastas": "mantas@example.com"},
    {"vardas": "Gabija Gabijaitė", "telefonas": "+37060000006", "el_pastas": "gabija@example.com"},
    {"vardas": "Lukas Lukaitis", "telefonas": "+37060000007", "el_pastas": "lukas@example.com"},
    {"vardas": "Eglė Eglaitė", "telefonas": "+37060000008", "el_pastas": "egle@example.com"},
    {"vardas": "Karolis Karolaitis", "telefonas": "+37060000009", "el_pastas": "karolis@example.com"},
    {"vardas": "Aistė Aistaitė", "telefonas": "+37060000010", "el_pastas": "aiste@example.com"},
]


def populate():
    # Jei nori pradėti nuo švarios DB (nebūtina):
    # db.session.query(Pastaba).delete()
    # db.session.query(Kontaktas).delete()

    contact_rows = []
    for data in KONTAKTAI:
        kontaktas = Kontaktas(
            vardas=data["vardas"],
            telefonas=data["telefonas"],
            el_pastas=data["el_pastas"]
        )
        contact_rows.append(kontaktas)

    # 1 kontaktui pridedam kelias pastabas (kaip dėstytojo project1.atlikti_darbai.extend)
    kontaktas1: Kontaktas = contact_rows[0]
    kontaktas1.pastabos.extend(
        [
            Pastaba(tekstas="Skambinti pirmadienį dėl susitikimo", tipas="Skambutis"),
            Pastaba(tekstas="Patikslinti el. pašto adresą", tipas="Pastaba"),
            Pastaba(tekstas="Išsiųsti pasiūlymą PDF formatu", tipas="Email"),
        ]
    )

    # 2 kontaktui pridedam kelias pastabas
    kontaktas2: Kontaktas = contact_rows[1]
    kontaktas2.pastabos.extend(
        [
            Pastaba(tekstas="Pakviesti į renginį", tipas="Skambutis"),
            Pastaba(tekstas="Sutarta perskambinti po savaitės", tipas="Skambutis"),
            Pastaba(tekstas="Išsiųstas sveikinimas gimtadienio proga", tipas="Email"),
            Pastaba(tekstas="Priminti apie dokumentus", tipas="Pastaba"),
        ]
    )

    db.session.add_all(contact_rows)
    db.session.commit()
    print("Database populated with predefined contact data.")


if __name__ == "__main__":
    with app.app_context():
        populate()