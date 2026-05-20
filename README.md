# 🏥 Hospital Management System

A command-line **Hospital Management DBMS** built with **Python** and **SQLite**. Designed as a mini-project for learning database management fundamentals.

---

## 📁 Project Structure

```
hospital_mgmt/
│
├── main.py          # Entry point
├── database.py      # DB init & connection helper
├── menus.py         # All CLI menus
├── patients.py      # Patient CRUD
├── doctors.py       # Doctor CRUD
├── appointments.py  # Appointment booking & management
├── records.py       # Medical records
├── billing.py       # Billing & payments
└── hospital.db      # SQLite database (auto-created on first run)
```

---

## ✨ Features

| Module | Features |
|---|---|
| **Patients** | Add, View, Search, Update, Delete |
| **Doctors** | Add, View, Search, Update, Toggle Availability |
| **Appointments** | Book, View, Update Status, Cancel (with clash detection) |
| **Medical Records** | Add diagnosis/prescription, View by patient |
| **Billing** | Generate bills, Mark as paid, View pending dues |

---

## ⚙️ Requirements

- Python 3.7+
- No external libraries required (uses built-in `sqlite3`)

---

## 🚀 How to Run

```bash
# Clone the repo
git clone https://github.com/<your-username>/hospital-management-system.git
cd hospital-management-system

# Run the project
python main.py
```

The SQLite database (`hospital.db`) is created automatically on the first run.

---

## 🗃️ Database Schema

```
patients       → patient_id, name, age, gender, phone, address, blood_group
doctors        → doctor_id, name, specialization, phone, email, available
appointments   → appointment_id, patient_id, doctor_id, date, time, status, reason
medical_records→ record_id, patient_id, doctor_id, diagnosis, prescription, notes
billing        → bill_id, patient_id, appointment_id, amount, paid
```

---

## 📸 Sample Output

```
╔══════════════════════════════╗
║   HOSPITAL MANAGEMENT SYSTEM ║
╠══════════════════════════════╣
║  1. Patient Management       ║
║  2. Doctor Management        ║
║  3. Appointment Management   ║
║  4. Medical Records          ║
║  5. Billing                  ║
║  0. Exit                     ║
╚══════════════════════════════╝
```

---

## 👨‍💻 Tech Stack

- **Language**: Python 3
- **Database**: SQLite (via `sqlite3` standard library)
- **Interface**: Command-Line (CLI)

---

## 📝 License

MIT License – free to use and modify.
