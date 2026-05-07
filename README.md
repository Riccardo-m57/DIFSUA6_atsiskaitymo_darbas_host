[README.md](https://github.com/user-attachments/files/27480787/README.md)
# 📒 Contact Book – Flask Web Application

A full-stack **CRUD web application** built with Python and Flask for managing contacts and notes.

## 🚀 Features

- **View all contacts** – main list view with search functionality
- **Search contacts** – filter contacts by name (case-insensitive)
- **Add new contact** – create a new contact (name, phone, email)
- **Edit contact** – update an existing contact's information
- **Delete contact** – remove a contact
- **Add notes to contacts** – attach notes to each contact (type: Call, Note, Email)

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3 | Backend language |
| Flask | Web framework |
| SQLAlchemy | ORM / Database |
| SQLite | Database |
| Jinja2 | HTML templating |
| HTML / CSS | Frontend |

## 📁 Project Structure

```
contact_book/
├── static/          # CSS, JS, images
├── templates/       # HTML templates (Jinja2)
│   ├── index.html
│   ├── one_contact.html
│   ├── new_contact.html
│   └── edit_contact.html
├── app.py           # Flask routes (CRUD)
├── models.py        # SQLAlchemy models
├── config.py        # App configuration
├── main.py          # App entry point
├── db.populate.py   # Sample data seeder
└── requirements.txt
```

## ⚙️ Installation & Setup

```bash
# 1. Clone the repository
git clone https://github.com/Riccardo-m57/Contact_book_host.git
cd Contact_book_host

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python main.py
```

Then open your browser at: **http://localhost:5005**

## 🌱 Seed Sample Data

```bash
python db.populate.py
```

This will create 10 sample contacts with notes.

## 🗄️ Database Models

### `Contact` (contacts table)
| Column | Type | Description |
|---|---|---|
| `id` | Integer | Primary key |
| `vardas` | String | Contact name (required) |
| `telefonas` | String | Phone number (required) |
| `el_pastas` | String | Email address (optional) |
| `ivedimo_data` | DateTime | Auto-set on creation |

**Properties:**
- `pilnas_kontaktas` – returns formatted one-line contact info
- `turi_el_pasta` – returns `True` if email exists

### `Note` (notes table)
| Column | Type | Description |
|---|---|---|
| `id` | Integer | Primary key |
| `tekstas` | String | Note content (required) |
| `tipas` | String | Note type: `Call`, `Email`, `Note` |
| `kontaktas_id` | FK → contacts.id | Linked contact |

**Relationship:** One `Contact` → Many `Notes` (cascade delete)

## 📌 API Routes

| Method | Route | Description |
|---|---|---|
| GET | `/` | List all contacts |
| GET | `/?paieska=Jonas` | Search contacts by name |
| GET/POST | `/new` | Create new contact |
| GET/POST | `/kontaktai/<id>` | View contact + add note |
| GET/POST | `/kontaktai/update/<id>` | Edit contact |
| POST | `/kontaktai/delete/<id>` | Delete contact |

## 👨‍💻 Author

**Riccardo** – [github.com/Riccardo-m57](https://github.com/Riccardo-m57)
